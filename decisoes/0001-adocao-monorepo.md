# ADR 0001 — Adoção do monorepo + arquitetura agêntica

- **Status:** aceito (primeiro commit)
- **Contexto:** conhecimento do núcleo se perde quando o analista sai; cada um trabalha
  "no seu canto"; o CIP anterior propôs sem implementar. Claude Code foi disponibilizado.
- **Decisão:** criar um monorepo único versionado com a carta indexada, projetos e uma
  arquitetura de agentes (CLAUDE.md + subagents + skills + hooks + indexadores).
- **Consequências:** padroniza entrega, preserva memória, e dá ao agente base confiável.
  Exige disciplina de Git (o núcleo tem maturidade baixa) — por isso a arquitetura é
  incremental e sem CI/PR obrigatório no início.
- **Alternativas descartadas:** repositórios separados por projeto (fragmenta memória);
  só documentação no Notion (foi o que não saiu do papel na gestão anterior).
