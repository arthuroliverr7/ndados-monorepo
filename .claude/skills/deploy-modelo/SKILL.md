---
name: deploy-modelo
description: >
  Checklist e processo para tirar um modelo de CD do notebook e colocá-lo em produção
  com validação. Use SEMPRE que um projeto de Ciência de Dados chegar à etapa de
  entrega de modelo — deploy é obrigatório no NDados.
---

# Deploy de modelo (CD)

Processo enxuto. O detalhe operacional fica em `referencia/checklist-deploy.md` — abra
só quando for executar, não para consultar o passo a passo.

## Quando dispara
Todo projeto de CD com modelo. Se o cronograma não previu deploy, **pare e sinalize**:
isso é subdimensionamento (aprendizado Hypera).

## Processo (5 passos)
1. **Baseline acordado** — definir, antes da modelagem, contra o que o resultado será
   medido em produção (métrica de negócio, não só técnica).
2. **Empacotar** — modelo + pré-processamento versionados; dependências fixadas.
3. **Integrar** — expor o modelo no fluxo do cliente (API, job agendado, ou BI).
4. **Validar em produção** — comparar resultado real contra o baseline do passo 1.
5. **Monitorar + roadmap** — observabilidade mínima e proposta de retreinamento →
   é o que abre o segundo contrato.

## Saída esperada
Modelo rodando no fluxo do cliente + relatório de validação contra baseline +
1 decisão registrada em `projetos/<nome>/decisoes/`.
