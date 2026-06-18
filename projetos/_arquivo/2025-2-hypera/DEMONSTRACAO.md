# Demonstração prática — como a arquitetura teria mudado o Hypera

> Item 4 do edital. Projeto real: Hypera (CD). Mostra a arquitetura em uso, não no abstrato.

## O que aconteceu (sem a arquitetura)
Modelo de 99,2% de precisão validado no notebook, entregue, e nunca colocado em
produção. Resultado: impacto operacional zero e nenhum gancho para 2º contrato.

## Em qual etapa o agente entraria
Em **três** momentos, não no fim:

1. **Dimensionamento (pré-venda).** O `especialista-cd` carrega a skill
   `dimensionamento` e o princípio "deploy obrigatório". Ao montar a proposta, ele
   força a pergunta: "onde este modelo vai rodar na operação da Hypera e contra qual
   baseline medimos?" — antes de fechar prazo. O cronograma já nasce com deploy.

2. **Modelagem (execução).** Em MODO APRENDIZADO, o agente não entrega o modelo pronto:
   pede a hipótese do analista, revisa o código dele e explica trade-offs. O analista
   aprende; o núcleo não fica dependente.

3. **Entrega (a etapa que faltou).** Quando o analista salva o notebook, o hook
   `valida-notebook.sh` dispara automaticamente porque o `RESUMO.md` não menciona
   deploy, e devolve o lembrete. O agente então conduz a skill `deploy-modelo`
   (empacotar → integrar → validar contra baseline → monitorar).

## Que dúvidas/tarefas o agente resolve
- "Esse modelo está pronto para entregar?" → não, falta deploy (apontado, não opcional).
- "Como coloco isso na operação do cliente?" → 5 passos da skill `deploy-modelo`.
- "Como justifico um segundo projeto?" → modelo em produção gera dado real + roadmap.

## Como reduz retrabalho
O retrabalho clássico do Hypera seria reabrir o projeto meses depois para tentar
"produtizar" um modelo que já esfriou (ambiente, dados e contexto mudaram). O hook
+ o especialista impedem que o projeto seja dado como concluído sem deploy — o
retrabalho deixa de existir porque a etapa nunca é pulada.

## Como apoia revisão técnica e documentação
- Cada decisão técnica vira um ADR em `decisoes/` (ver `0001-deploy-obrigatorio.md`).
- O `RESUMO.md` versionado deixa o projeto auditável em 1 página.
- A revisão é do agente sobre o código do analista (revisão > autoria).

## Estimativa de ganho (conservadora, a validar)
- **Retrabalho de produtização evitado:** ~20-40h por projeto de CD que hoje morre no
  notebook e precisa ser "ressuscitado" (ou simplesmente é perdido).
- **Onboarding técnico:** explicação no fluxo reduz o tempo de um analista júnior virar
  produtivo em CD (estimar via baseline antes/depois — vira indicador da iniciativa).
- **Fidelização:** sair de ~8% exige modelo em produção; o ganho de 1 segundo contrato
  de CD (~R$43k de ticket médio) paga a iniciativa muitas vezes.
> Números a confirmar com dados do núcleo — propositalmente conservadores.
