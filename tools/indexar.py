#!/usr/bin/env python3
"""Indexador leve do monorepo NDados.

Varre carta/ e projetos/ e regenera arquivos INDEX como tabela: caminho + 1 linha de
resumo. O objetivo e' permitir recuperacao SOB DEMANDA: os agentes leem o INDEX (barato)
e abrem so' o documento relevante, em vez de carregar tudo no contexto (caro).

Uso:
    python tools/indexar.py            # regenera os indices
    python tools/indexar.py --check    # so' verifica, nao escreve (para hook/CI futuro)

Sem dependencias externas (stdlib apenas).
"""
from __future__ import annotations
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def primeira_linha_util(md: Path) -> str:
    """Retorna o primeiro paragrafo nao-vazio e nao-titulo do arquivo (resumo de 1 linha)."""
    titulo = ""
    for linha in md.read_text(encoding="utf-8").splitlines():
        s = linha.strip()
        if not s:
            continue
        if s.startswith("#"):
            if not titulo:
                titulo = s.lstrip("# ").strip()
            continue
        if s.startswith(">"):
            continue
        return (titulo + " — " if titulo else "") + s[:120]
    return titulo or md.stem


def indexar_pasta(pasta: Path, saida: Path, ignora: set[str]) -> int:
    arquivos = sorted(
        p for p in pasta.rglob("*.md")
        if p.name not in ignora and p.name != "INDEX.md"
    )
    linhas = [
        f"# INDEX — {pasta.name} (gerado por tools/indexar.py)",
        "",
        "| Caminho | Resumo |",
        "|---------|--------|",
    ]
    for p in arquivos:
        rel = p.relative_to(RAIZ).as_posix()
        linhas.append(f"| `{rel}` | {primeira_linha_util(p)} |")
    saida.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return len(arquivos)


def main() -> int:
    check = "--check" in sys.argv
    alvos = [
        (RAIZ / "carta", RAIZ / "carta" / "INDEX.md", set()),
        (RAIZ / "decisoes", RAIZ / "decisoes" / "INDEX.md", set()),
    ]
    total = 0
    for pasta, saida, ignora in alvos:
        if not pasta.exists():
            continue
        if check:
            n = len([p for p in pasta.rglob("*.md") if p.name != "INDEX.md"])
            print(f"[check] {pasta.name}: {n} documentos")
        else:
            n = indexar_pasta(pasta, saida, ignora)
            print(f"[ok] {saida.relative_to(RAIZ)} regenerado ({n} documentos)")
        total += n
    print(f"Total: {total} documentos indexados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
