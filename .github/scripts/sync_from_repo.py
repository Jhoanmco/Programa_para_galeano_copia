import os
import json
import subprocess
import urllib.request

TARGET_ROOTS = ["Proyecto", "docs/requisitos", "docs/investigacion"]
IGNORE_DIRS = {".git", ".github", "node_modules", "venv", "__pycache__", "dist", "build"}
ALLOWED_EXTS = {
    ".py", ".js", ".ts", ".jsx", ".tsx", ".php", ".java", ".go",
    ".sql", ".md", ".yml", ".yaml", ".json"
}

TEMPLATE_PATHS = [
    ".github/ISSUE_TEMPLATE/epica.md",
    ".github/ISSUE_TEMPLATE/historia-tecnica.md",
    ".github/ISSUE_TEMPLATE/historia-usuario.md",
    ".github/ISSUE_TEMPLATE/requisito.md",
    "docs/definition-of-ready.md",
    "docs/definition-of-done.md",
]


def read_file_safe(path, limit=3000):
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()[:limit]
    except Exception:
        return ""


def collect_project_files():
    chunks = []
    for root in TARGET_ROOTS:
        if not os.path.exists(root):
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
            for fname in sorted(filenames):
                ext = os.path.splitext(fname)[1].lower()
                if ext in ALLOWED_EXTS:
                    full_path = os.path.join(dirpath, fname)
                    content = read_file_safe(full_path, limit=2500)
                    chunks.append(f"=== {full_path} ===\n{content}\n")
    return "\n".join(chunks)[:55000]


def collect_templates_and_rules():
    refs = []
    for path in TEMPLATE_PATHS:
        if os.path.exists(path):
            refs.append(f"=== {path} ===\n{read_file_safe(path, limit=2000)}\n")
    return "\n".join(refs)


def collect_diagrams():
    diagrams = []
    diag_dir = "docs/diagramas"
    if os.path.exists(diag_dir):
        for fname in sorted(os.listdir(diag_dir)):
            full_path = os.path.join(diag_dir, fname)
            if os.path.isfile(full_path):
                diagrams.append(f"=== {full_path} ===\n{read_file_safe(full_path, limit=3000)}\n")
    return "\n".join(diagrams)


def get_existing_issues():
    res = subprocess.run(
        ["gh", "issue", "list", "--state", "all", "--limit", "100", "--json", "title"],
        capture_output=True,
        text=True,
    )
    if res.returncode == 0 and res.stdout.strip():
        try:
            return [item["title"] for item in json.loads(res.stdout)]
        except Exception:
            return []
    return []


def call_llm(prompt):
    api_key = os.environ["LLM_API_KEY"]
    api_url = os.environ.get("LLM_API_URL", "https://api.openai.com/v1/chat/completions")
    model = os.environ.get("LLM_MODEL", "gpt-4o-mini")

    payload = {
        "model": model,
        "response_format": {"type": "json_object"},
        "messages": [
            {
                "role": "system",
                "content": (
                    "Analiza los archivos del proyecto y devuelve ÚNICAMENTE un JSON válido con:\n"
                    "1. 'diagrams': lista de objetos {'filename': 'arquitectura.md', 'content': '...'} "
                    "con diagramas Mermaid actualizados para guardar en docs/diagramas/.\n"
                    "2. 'new_issues': lista de objetos {'title': str, 'body': str, 'template_type': str} "
                    "para contenidos, requisitos o módulos nuevos que aún no existan en los issues. "
                    "Redacta 'body' siguiendo las plantillas en .github/ISSUE_TEMPLATE y criterios DoR/DoD."
                ),
            },
            {"role": "user", "content": prompt},
        ],
    }

    req = urllib.request.Request(
        api_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
    )
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        content = data["choices"][0]["message"]["content"]
        return json.loads(content)


def main():
    os.makedirs("docs/diagramas", exist_ok=True)
    prompt = (
        f"PLANTILLAS Y REGLAS:\n{collect_templates_and_rules()}\n\n"
        f"DIAGRAMAS ACTUALES:\n{collect_diagrams()}\n\n"
        f"ISSUES EXISTENTES (NO DUPLICAR):\n{json.dumps(get_existing_issues(), ensure_ascii=False)}\n\n"
        f"ARCHIVOS DEL PROGRAMA Y DOCS:\n{collect_project_files()}"
    )

    result = call_llm(prompt)

    for diag in result.get("diagrams", []):
        fname = os.path.basename(diag.get("filename", "arquitectura.md"))
        if not fname.endswith(".md"):
            fname += ".md"
        out_path = os.path.join("docs/diagramas", fname)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(diag.get("content", "").strip() + "\n")

    with open("new_issues.json", "w", encoding="utf-8") as f:
        json.dump(result.get("new_issues", []), f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
