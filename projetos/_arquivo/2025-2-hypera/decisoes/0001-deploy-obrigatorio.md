# ADR 0001 — Deploy passa a ser etapa obrigatória em CD

- **Data:** retroativo (aprendizado pós-Hypera)
- **Status:** aceito — parcialmente superado pelo ADR 0002 (deploy passa a ser decisão
  consciente de escopo, não obrigação universal). Mantido como registro do aprendizado original.
- **Contexto:** O projeto Hypera entregou um modelo de 99,2% de precisão que nunca
  entrou em produção. Execução técnica impecável, impacto real nulo, zero fidelização.
- **Decisão:** Todo projeto de CD inclui, no cronograma e na proposta, as etapas de
  deploy e validação em produção contra baseline de negócio. Sem deploy, o projeto não
  é considerado entregue.
- **Consequências:** ticket e prazo sobem (deploy era subdimensionado), mas cria
  dependência técnica, gera dado real de performance e abre o segundo contrato.
- **Reforço automático:** o hook `valida-notebook.sh` avisa quando um notebook de CD é
  criado sem deploy mencionado no RESUMO; o especialista-cd carrega a skill
  `deploy-modelo`.
