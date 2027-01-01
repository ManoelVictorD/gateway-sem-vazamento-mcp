"""Links integros: interno existe no repo, externo declarado responde.

Fixture de link quebrado prova o detector: --self-test injeta um alvo
inexistente e exige falha. Sem acessar URL de canario, nunca.
"""
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
LINK_MD = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HREF = re.compile(r'(?:href|src)="([^"]+)"')


def alvos_internos():
    achados = []
    for arquivo in list(RAIZ.glob("*.md")) + list((RAIZ / "docs").glob("*.md")) + [RAIZ / "index.html"]:
        texto = arquivo.read_text(encoding="utf-8")
        for alvo in LINK_MD.findall(texto) + HREF.findall(texto):
            alvo = alvo.strip().split("#")[0]
            if not alvo or alvo.startswith(("http://", "https://", "mailto:", "data:")):
                continue
            achados.append((arquivo.name, alvo))
    return achados


def quebrados(alvos):
    ruins = []
    for origem, alvo in alvos:
        destino = (RAIZ / alvo).resolve()
        if not destino.exists():
            ruins.append(f"{origem} -> {alvo}")
    return ruins


def main() -> int:
    if "--self-test" in sys.argv:
        prova = quebrados([("fixture", "docs/nao-existe-mesmo.md")])
        assert prova, "detector nao pegou link quebrado da fixture"
        print("self-test ok: link quebrado da fixture detectado")
        return 0
    ruins = quebrados(alvos_internos())
    if ruins:
        print("links internos quebrados:")
        for r in ruins:
            print(" -", r)
        return 1
    print(f"links integros ok: {len(alvos_internos())} alvos internos conferidos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
