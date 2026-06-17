# Template de Especialista NDados

> Como criar um novo especialista (subagent) para um portfólio ou tipo de projeto.
> Copie o bloco abaixo para `.claude/agents/especialista-<nome>.md`, preencha os 7
> campos e mantenha-o **enxuto** (um especialista inchado custa tokens em toda
> delegação). Especialistas são carregados no início da sessão; ao editar, reinicie o
> Claude Code (ou use `/agents`).

---

## Os 7 campos obrigatórios

1. **Objetivo do especialista** — em uma frase, o que ele existe para fazer.
2. **Escopo de atuação** — que tipos de tarefa/portfólio ele cobre e quais NÃO.
3. **Conhecimentos necessários** — quais arquivos da `carta/`, skills e referências
   ele carrega (e a ordem). Aponte para resumos indexados, não documentos inteiros.
4. **Prompt de comportamento** — o system prompt (corpo do arquivo). Sempre inclua o
   MODO APRENDIZADO (ver `.claude/rules/aprendizado-junior.md`).
5. **Base de conhecimento esperada** — o que precisa existir no repo para ele funcionar
   bem (ex.: resumo do portfólio na `carta/`, skill X, histórico de projetos).
6. **Limites de atuação** — fronteiras de segurança e de papel (não fecha proposta, não
   acessa dado de cliente sem confirmação, não comita segredo, etc.).
7. **Forma de atualização ao longo do projeto** — quem atualiza, quando e a partir do
   quê (ex.: ao encerrar um projeto, as decisões viram aprendizado e atualizam o resumo
   da `carta/` via `tools/indexar.py`).

---

## Bloco para copiar

```markdown
---
name: especialista-<nome>
description: >
  [Campo 2 — Escopo, em linguagem de roteamento. Diga as situações/frases que devem
  invocar este especialista. Use "PROATIVAMENTE" se quiser delegação automática.]
tools: Read, Grep, Glob, Bash, Edit   # restrinja ao mínimo necessário
model: sonnet                          # haiku para tarefas leves/leitura; sonnet p/ execução
---

# [Campo 1 — Objetivo em uma frase]

## Conhecimento que você carrega   # Campo 3 + Campo 5
- carta/<portfolio>.md (abrir primeiro)
- carta/padroes-entrega.md
- skill <nome> quando a etapa pedir

## Princípios inegociáveis           # regras específicas do portfólio

## MODO APRENDIZADO (padrão)          # Campo 4 — comportamento
- Pergunte a hipótese do analista antes de entregar código.
- Explique o porquê das decisões.
- Registre decisão em projetos/<nome>/decisoes/ e gere nota "O que você aprendeu".

## Limites de atuação                 # Campo 6
- ...

## Atualização                        # Campo 7
- Ao encerrar projeto, transforme decisões em aprendizado e rode tools/indexar.py.
```
