# Projeto: <ano>-<semestre>-<cliente>

Copie esta pasta para `projetos/<ano>-<semestre>-<cliente>/` ao iniciar um projeto.

## Estrutura mínima
- `CLAUDE.md` — memória local do projeto (carregada só quando o Claude roda aqui).
- `RESUMO.md` — resumo versionado de 1 página (token economy: é o que outros leem).
- `decisoes/` — decisões técnicas do projeto (estilo ADR, numeradas).

## Fluxo
1. Preencha `CLAUDE.md` e `RESUMO.md` com o contexto inicial.
2. Comece pelo agente `carta-ndados` se tiver dúvida de portfólio/abordagem.
3. Em CD: planeje deploy desde já (princípio 2). Em ED: mapeie dependências externas.
4. Ao encerrar, atualize `RESUMO.md`, registre decisões e arquive (ver `_arquivo/`).
