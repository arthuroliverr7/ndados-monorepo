# CLAUDE.md — Constituição do monorepo NDados

> Este arquivo é carregado automaticamente em **toda** sessão de Claude Code neste
> repositório. Ele é a camada de **regras fixas**: deve ser curto, estável e de alto
> valor. Conhecimento que muda com frequência NÃO vem para cá — vai para `carta/`
> (indexada) ou para a memória local de cada projeto (`projetos/<nome>/CLAUDE.md`).

## O que é este repositório

Monorepo do Núcleo de Análise e Inteligência de Dados (NDados) da Poli Júnior.
Reúne, num só lugar versionado, o conhecimento institucional do núcleo (a carta de
soluções), os projetos executados e a arquitetura de agentes que apoia os analistas
durante a execução.

## Os 3 princípios (não negociáveis)

1. **O agente ensina, não pilota.** O objetivo é desenvolver o analista júnior, não
   substituí-lo. Antes de entregar código pronto, peça a hipótese do analista,
   explique o *porquê* da decisão e registre o aprendizado. Veja
   `.claude/rules/aprendizado-junior.md`.
2. **Em CD, o destino do modelo é sempre decisão consciente, nunca omissão.** Antes de
   qualquer modelagem, o destino do modelo (vai para produção ou não) precisa estar
   explícito e acordado no escopo. Deploy + validação em produção é o caminho fortemente
   recomendado e o default do núcleo — modelo não deveria "morrer no notebook". Mas não
   é uma obrigação cega: produtos cujo entregável é um diagnóstico não exigem deploy.
   O inegociável é decidir e registrar; o erro do Hypera não foi "faltar deploy", foi a
   ausência ser acidental. Quando o modelo é feito para operar, ver "Regra de escopo de
   CD" no `especialista-cd`. (Caso Hypera — ver `projetos/2025-2-hypera/`.)
3. **Contexto é caro: carregue o mínimo necessário.** Ver política abaixo.

## Como o contexto é organizado (economia de tokens)

Três camadas, do mais barato/estável ao mais caro/volátil:

| Camada | Onde vive | Quando carrega | Regra |
|--------|-----------|----------------|-------|
| Regras fixas | este `CLAUDE.md` + `.claude/rules/` | sempre | manter curto |
| Memória curta | `projetos/<nome>/CLAUDE.md` e `RESUMO.md` | só no projeto ativo | 1 página |
| Docs indexadas | `carta/`, `decisoes/`, projetos arquivados | sob demanda, via índice | nunca o doc inteiro |

**Regra de ouro:** nunca leia um documento inteiro quando um `RESUMO.md` ou um
`INDEX.md` resolve. Rode `python tools/indexar.py` e use o índice para localizar e
abrir **apenas** o trecho relevante. Projeto encerrado vai para `projetos/_arquivo/`
compactado em uma página (ver `projetos/_arquivo/README.md`).

## Mapa do repositório

```
CLAUDE.md                  você está aqui (regras fixas)
carta/                     conhecimento institucional indexado (a carta de soluções)
.claude/agents/            especialistas (subagents) — um por portfólio + o roteador
.claude/skills/            workflows reutilizáveis (EDA, deploy, dimensionamento)
.claude/hooks/             validação e automação (segredos, deploy, decisões)
.claude/rules/             regras modulares (anti-dependência de IA)
.claude/settings.json      permissões + registro dos hooks
projetos/                  projetos do núcleo (+ _template e _arquivo)
decisoes/                  memória de decisões do núcleo (estilo ADR)
templates/                 template para criar novos especialistas
tools/indexar.py           indexador leve (gera os INDEX.md)
```

## Agentes disponíveis

- **carta-ndados** — roteador. Conhece a carta inteira e decide qual especialista
  chamar. Comece por ele quando a tarefa não for óbvia.
- **especialista-ed / -cd / -ia** — um por portfólio. Cada um tem contexto isolado
  (não polui a conversa principal) e ferramentas restritas ao que precisa.

## Convenções para manter o repo limpo

- Nomes de projeto: `<ano>-<semestre>-<cliente>` (ex.: `2025-2-hypera`).
- Todo projeto nasce de `projetos/_template/`.
- Toda decisão estrutural vira um arquivo em `decisoes/` (numerado).
- Segredos e credenciais **nunca** entram no repo (o hook bloqueia — mas confira).
- Notebook entregue sem caminho de deploy é avisado pelo hook `valida-notebook.sh`.
