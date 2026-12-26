"""Confere o plugin contra o MAPA.md. Uso: python3 -I conferir.py [--escrever]

--escrever refaz a tabela de playbooks do MAPA.md a partir das skills."""
import json
import re
import sys
from pathlib import Path

CAMPOS = ("Recebe", "Entrega", "Nunca", "Pronto quando")
NOME = re.compile(r"^[a-z]+(ar|er|ir)(-[a-z0-9]+)+$")
PRIVADO = re.compile(r"(?<![\w.])@[a-z0-9._]{4,}|(drive|docs)\.google\.com/|\+55\s?\d|/home/\w|[A-Z]:\\Users|instagram\.com/\w", re.I)
BLOCO = re.compile(r"(<!-- playbooks -->\n).*?(<!-- /playbooks -->)", re.S)


def ler_skill(arquivo):
    texto = arquivo.read_text(encoding="utf-8")
    dados = dict(re.findall(r"^(name|description): *(.+)$", texto.split("\n---", 1)[0], re.M))
    for campo in CAMPOS:
        achado = re.search(rf"^- \*\*{campo}:\*\* *(.+)$", texto, re.M)
        dados[campo] = achado.group(1).strip() if achado else ""
    return dados


def tabela(skills):
    linhas = ["| Playbook | " + " | ".join(CAMPOS) + " |", "|---" * (len(CAMPOS) + 1) + "|"]
    linhas += [f"| `{n}` | " + " | ".join(s[c].replace("|", "\\|") for c in CAMPOS) + " |" for n, s in skills.items()]
    return "\n".join(linhas) + "\n"


def conferir(raiz):
    erros = []
    mapa = (raiz / "MAPA.md").read_text(encoding="utf-8")
    leia = (raiz / "README.md").read_text(encoding="utf-8")
    skills = {p.parent.name: ler_skill(p) for p in sorted((raiz / "plugin/skills").glob("*/SKILL.md"))}
    vocabulario = mapa.split("## Vocabulário", 1)[1].split("\n## ", 1)[0]
    termos = [t.lower() for t in re.findall(r"^\| \*\*(.+?)\*\*", vocabulario, re.M)]
    for nome, s in skills.items():
        if s.get("name") != nome:
            erros.append(f"{nome}: o name do SKILL.md é diferente do nome da pasta")
        if not NOME.match(nome):
            erros.append(f"{nome}: o nome não é verbo no infinitivo e objeto")
        if "Use quando" not in s.get("description", ""):
            erros.append(f"{nome}: a description não diz \"Use quando\"")
        erros += [f"{nome}: falta a linha \"{c}\"" for c in CAMPOS if not s[c]]
        for campo in ("Recebe", "Entrega"):
            if s[campo] and not any(re.search(r"\b" + t[:5], s[campo].lower()) for t in termos):
                erros.append(f"{nome}: \"{campo}\" não usa nenhum termo do vocabulário")
        if f"`{nome}`" not in leia:
            erros.append(f"{nome}: falta na tabela do README.md")
    receitas = {p.stem for p in (raiz / "plugin/skills").glob("*/receitas/*.json")}
    for arquivo in (raiz / "plugin/skills").glob("*/references/modos.md"):
        modos = set(re.findall(r"^\| `(.+?)`", arquivo.read_text(encoding="utf-8"), re.M))
        erros += [f"modo e receita com nomes diferentes: {n}" for n in sorted(modos ^ receitas)]
    versoes = {json.loads((raiz / p).read_text(encoding="utf-8"))["version"]
               for p in ("plugin/plugin.json", "plugin/.claude-plugin/plugin.json")}
    if len(versoes) != 1:
        erros.append(f"versões diferentes nos dois manifestos: {sorted(versoes)}")
    for arquivo in sorted((raiz / "plugin").rglob("*")):
        if arquivo.is_file() and arquivo.suffix in (".md", ".json", ".py", ".txt", ".js"):
            for i, linha in enumerate(arquivo.read_text(encoding="utf-8").splitlines(), 1):
                if PRIVADO.search(linha):
                    erros.append(f"{arquivo.relative_to(raiz).as_posix()}:{i}: perfil, link, telefone ou caminho pessoal")
    if tabela(skills) not in mapa:
        erros.append("MAPA.md: tabela de playbooks desatualizada; rode com --escrever")
    return erros, skills


def main():
    raiz = Path(__file__).resolve().parent
    if "--escrever" in sys.argv:
        mapa = raiz / "MAPA.md"
        novo = tabela(conferir(raiz)[1])
        mapa.write_text(BLOCO.sub(lambda m: m[1] + novo + m[2], mapa.read_text(encoding="utf-8")), encoding="utf-8")
    erros, skills = conferir(raiz)
    print("\n".join(erros) if erros else f"ok: {len(skills)} playbooks dentro do mapa")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
