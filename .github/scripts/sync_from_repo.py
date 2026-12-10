import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

WATCHED_PREFIXES = ("Proyecto/", "docs/requisitos/", "docs/investigacion/")
IGNORED_BASENAMES = {
    "package-lock.json",
    "pnpm-lock.yaml",
    "yarn.lock",
    "composer.lock",
    "poetry.lock",
    "Cargo.lock",
    "Gemfile.lock",
    ".DS_Store",
}
IGNORED_PARTS = {"node_modules", ".git", "dist", "build", "__pycache__", ".venv", "venv"}
DIAGRAMS_DIR = Path("docs/diagramas")
MAIN_DIAGRAM_FILE = DIAGRAMS_DIR / "arquitectura-y-flujo.md"


def run_cmd(cmd: list[str]) -> str:
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return res.stdout.strip()


def is_watched_relevant_file(path_str: str) -> bool:
    if not path_str.startswith(WATCHED_PREFIXES):
        return False
    p = Path(path_str)
    if p.name in IGNORED_BASENAMES:
        return False
    if any(part in IGNORED_PARTS for part in p.parts):
        return False
    return p.exists() and p.is_file()


def get_changed_files() -> list[str]:
    try:
        output = run_cmd(["git", "diff", "--name-only", "HEAD~1", "HEAD"])
    except subprocess.CalledProcessError:
        output = run_cmd(["git", "ls-files"])

    files = []
    for line in output.splitlines():
        path = line.strip()
        if path and is_watched_relevant_file(path):
            files.append(path)
    return files


def read_files_context(paths: list[str], max_chars: int = 10000) -> str:
    chunks = []
    total = 0
    for p in paths:
        try:
            content = Path(p).read_text(encoding="utf-8", errors="replace")
        except Exception as e:
            content = f"[No se pudo leer el archivo: {e}]"
        block = f"### Archivo: {p}\n```markdown\n{content[:3000]}\n```\n"
        if total + len(block) > max_chars:
            break
        chunks.append(block)
        total += len(block)
    return "\n".join(chunks)


def get_existing_diagram() -> str:
    if MAIN_DIAGRAM_FILE.exists():
        return MAIN_DIAGRAM_FILE.read_text(encoding="utf-8", errors="replace")
    return ""


def get_existing_issues_titles() -> list[str]:
    try:
        out = run_cmd(["gh", "issue", "list", "--state", "all", "--limit", "100", "--json", "title"])
        data = json.loads(out)
        return [item["title"] for item in data]
    except Exception:
        return []


def build_prompt(
    changed_files: list[str],
    files_context: str,
    existing_diagram: str,
    existing_issues: list[str],
) -> str:
    return f"""Analiza los siguientes cambios recientes en el repositorio de software y devuelve un JSON estricto con exactamente dos claves: "diagram_markdown" e "issues".

Archivos modificados:
{json.dumps(changed_files, ensure_ascii=False)}

Contenido de los archivos modificados:
{files_context}

Diagrama Mermaid actual (en {MAIN_DIAGRAM_FILE}):
{existing_diagram if existing_diagram else "(Aún no existe diagrama previo)"}

Títulos de issues ya existentes en el repositorio (NO los dupliques):
{json.dumps(existing_issues, ensure_ascii=False)}

Instrucciones de salida (formato JSON obligatorio):
1. "diagram_markdown": Documento Markdown completo con un título, breve descripción y un bloque ```mermaid (flowchart TD) actualizado que refleje la arquitectura, módulos o flujo descritos en los archivos. Si ya había diagrama previo, intégralo y actualízalo sin perder componentes válidos.
2. "issues": Lista de objetos con tareas técnicas NUEVAS detectadas en los cambios (máximo 5 tareas concretas y accionables). Cada objeto debe tener:
   - "title": Título corto y claro (ej. "Implementar servicio de autenticación RBAC").
   - "body": Descripción estructurada en Markdown con secciones "## Contexto", "## Tareas técnicas" (checklist `- [ ]`) y "## Criterios de aceptación".
   Si no hay tareas nuevas o ya existen en la lista de issues existentes, devuelve "issues": [].

Responde SOLO con un único objeto JSON válido, sin explicaciones fuera del JSON, sin comentarios // ni comas finales.

Reglas estrictas para el bloque ```mermaid:
- Usa siempre `flowchart TD`.
- Encierra SIEMPRE los textos de los nodos entre comillas dobles si contienen paréntesis, comas, barras o signos, por ejemplo: B["Inicio de sesión (correo institucional, contraseña encriptada)"] y I[("Tabla usuarios")].
- Usa identificadores simples sin espacios ni tildes para nodos y subgrafos (ej. `subgraph Usuario`, `subgraph Auth`, `A`, `B`, `I`, `J`).
- No uses caracteres HTML ni saltos de línea sin escapar dentro de las etiquetas de los nodos."""


def _clean_json_text(text: str) -> str:
    text = re.sub(r"/\*[\s\S]*?\*/", "", text)
    text = re.sub(r"(?m)^\s*//.*$", "", text)
    text = re.sub(r",\s*([}\]])", r"\1", text)
    return text.strip()


def call_llm(prompt: str, max_retries: int = 3) -> dict:
    api_key = os.environ["LLM_API_KEY"].strip()
    api_url = os.environ.get("LLM_API_URL", "https://api.openai.com/v1/chat/completions").strip()
    model = os.environ.get("LLM_MODEL", "gpt-4o-mini").strip()

    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "Eres un arquitecto de software y gestor técnico de proyectos. "
                    "Responde ÚNICAMENTE con un único objeto JSON válido, sin texto adicional, sin comentarios y sin bloques markdown."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.2,
    }

    if "openai.com" in api_url:
        payload["response_format"] = {"type": "json_object"}

    req = urllib.request.Request(
        api_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/Jhoanmco",
            "X-Title": "GitHub Actions Project Sync",
        },
        method="POST",
    )

    last_error: Exception | None = None

    for attempt in range(1, max_retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=35) as resp:
                raw = json.loads(resp.read().decode("utf-8"))

            msg = raw.get("choices", [{}])[0].get("message", {})
            raw_content = msg.get("content") or msg.get("reasoning") or ""
            content = raw_content.strip()

            if not content:
                raise RuntimeError(
                    f"El modelo '{model}' devolvió contenido vacío. Respuesta: {json.dumps(raw)[:500]}"
                )

            if content.startswith("```"):
                content = re.sub(r"^```(?:json)?\s*", "", content)
                content = re.sub(r"\s*```$", "", content).strip()

            cleaned = _clean_json_text(content)
            start = cleaned.find("{")
            if start == -1:
                raise RuntimeError(f"No se encontró JSON en la respuesta del modelo: {cleaned[:500]}")

            decoder = json.JSONDecoder(strict=False)
            obj, _ = decoder.raw_decode(cleaned[start:])
            if not isinstance(obj, dict):
                raise RuntimeError(f"La respuesta JSON no es un objeto: {type(obj)}")

            return obj

        except urllib.error.HTTPError as e:
            error_body = e.read().decode("utf-8", errors="replace")
            last_error = RuntimeError(
                f"Error HTTP {e.code} en {api_url} (modelo: {model}): {error_body}"
            )
        except (json.JSONDecodeError, RuntimeError, TimeoutError, urllib.error.URLError) as e:
            last_error = e

        if attempt < max_retries:
            print(f"Intento {attempt}/{max_retries} falló ({last_error}). Reintentando...")
            time.sleep(2 * attempt)

    raise RuntimeError(f"Falló call_llm tras {max_retries} intentos: {last_error}") from last_error


def sanitize_mermaid(md: str) -> str:
    def fix_brackets(match: re.Match) -> str:
        node_id = match.group(1)
        label = match.group(2).strip()
        if not (label.startswith('"') and label.endswith('"')):
            label = label.replace('"', "'")
            return f'{node_id}["{label}"]'
        return match.group(0)

    lines = []
    for line in md.splitlines():
        line = re.sub(r"\b([A-Za-z0-9_]+)\[([^\[\]\n]+)\]", fix_brackets, line)
        lines.append(line)
    return "\n".join(lines)


def main() -> None:
    changed_files = get_changed_files()
    if not changed_files:
        print("No hay archivos modificados en las rutas monitoreadas.")
        Path("new_issues.json").write_text("[]", encoding="utf-8")
        return

    print(f"Archivos detectados: {changed_files}")
    files_context = read_files_context(changed_files)
    existing_diagram = get_existing_diagram()
    existing_issues = get_existing_issues_titles()

    prompt = build_prompt(changed_files, files_context, existing_diagram, existing_issues)
    result = call_llm(prompt)

    diagram_md = result.get("diagram_markdown", "").strip()
    if diagram_md:
        diagram_md = sanitize_mermaid(diagram_md)
        DIAGRAMS_DIR.mkdir(parents=True, exist_ok=True)
        MAIN_DIAGRAM_FILE.write_text(diagram_md + "\n", encoding="utf-8")
        print(f"Diagrama actualizado en {MAIN_DIAGRAM_FILE}")

    issues = result.get("issues", [])
    if not isinstance(issues, list):
        issues = []

    Path("new_issues.json").write_text(json.dumps(issues, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Issues nuevos detectados: {len(issues)}")


if __name__ == "__main__":
    main()
