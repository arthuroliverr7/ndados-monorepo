# Monorepo NDados

Repositório único do Núcleo de Análise e Inteligência de Dados da Poli Júnior:
conhecimento institucional, projetos e a arquitetura de agentes de IA (Claude Code)
que apoia a execução.

Este é o **primeiro commit** da arquitetura — um template pensado para crescer junto
com o núcleo sem inchar.

## Por que um monorepo

Hoje cada analista trabalha "no seu canto", e o conhecimento de cada projeto sai do
núcleo junto com quem o executou. Um repositório único, versionado, resolve três
dores de uma vez: centraliza o histórico, padroniza a entrega e dá ao agente de IA
uma base confiável para apoiar — em vez de inventar.

## Começando (analista júnior, 5 minutos)

1. Instale o Claude Code: `npm install -g @anthropic-ai/claude-code`
   (requer Node.js 18+). Docs: https://docs.claude.com/en/docs/claude-code/overview
2. Clone este repositório e entre nele.
3. Rode `claude` na raiz. O `CLAUDE.md` é lido automaticamente — o agente já "conhece"
   o núcleo.
4. Para um projeto novo: copie `projetos/_template/` para
   `projetos/<ano>-<semestre>-<cliente>/` e siga o `README.md` de lá.
5. Em dúvida sobre qual portfólio/abordagem, peça ao agente **carta-ndados**; ele
   roteia para o especialista certo (`/agents` lista todos).

## O que NÃO esperar do agente

Ele **não** faz o projeto por você. Ele revisa, explica e documenta. Se você pedir
"resolve isso aí", ele vai te devolver perguntas antes do código — é de propósito
(ver `.claude/rules/aprendizado-junior.md`). A régua é: você sai de cada projeto
sabendo mais, não dependente.

## Estrutura

Ver o mapa completo em `CLAUDE.md`.

## Manutenção

- `python tools/indexar.py` regenera os índices (`carta/INDEX.md`, `decisoes/INDEX.md`).
- Projeto encerrado → `projetos/_arquivo/` (ver README de lá).
