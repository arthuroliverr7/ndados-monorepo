# ADR 0002 — Deploy em CD: decisão consciente de escopo, não obrigação universal

- **Data:** 2026-1 (gestão CIP atual)
- **Status:** aceito
- **Supersede:** parcialmente o ADR 0001 (`projetos/_arquivo/2025-2-hypera/decisoes/0001-deploy-obrigatorio.md`)
- **Contexto:** O ADR 0001, criado como aprendizado do caso Hypera, estabeleceu "deploy
  obrigatório em todo projeto de CD". A regra acertou no espírito mas errou no alcance:
  a carta de CD tem três produtos, e o Diagnóstico Estratégico de Dados (ex-EDA) entrega
  uma decisão de negócio, não um modelo em produção — não há o que deployar. Uma regra
  inegociável com exceção conhecida perde credibilidade: o analista que vê o agente exigir
  deploy de um diagnóstico aprende a ignorar a regra inclusive onde ela importa.
- **Decisão:** O inegociável passa a ser **o destino do modelo ser uma decisão consciente
  registrada no escopo**, nunca uma omissão. Em modelo feito para operar (preditivo,
  otimização), deploy + validação em produção continuam obrigatórios desde o
  dimensionamento. Em diagnóstico, deploy não é exigido, mas a ausência tem que estar
  acordada explicitamente na proposta. Deploy permanece o caminho fortemente recomendado
  e o default sempre que houver um modelo destinado a uso recorrente.
- **Consequências:** a regra fica mais honesta e mais forte — pega o Hypera com a mesma
  força (era um modelo de churn, feito para operar, cujo deploy foi omitido) e para de
  pegar o diagnóstico por engano. O hook `valida-notebook.sh` continua avisando, mas a
  mensagem orienta a registrar a decisão (não a obedecer cegamente).
- **Reflexo nos arquivos:** `CLAUDE.md` (princípio 2), `.claude/agents/especialista-cd.md`
  (princípios + seção "Regra de escopo de CD"), `.claude/agents/carta-ndados.md` (nota ao
  roteador), `.claude/hooks/valida-notebook.sh` (mensagem), `templates/especialista-cd-exemplo.md`.
