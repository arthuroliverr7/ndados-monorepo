---
name: dimensionamento
description: >
  Processo de dimensionamento de proposta (prazo/esforço) com diagnóstico técnico
  prévio. Use antes de estimar cronograma em qualquer projeto de ED ou CD.
---

# Dimensionamento com diagnóstico técnico (pré-projeto)

Causa-raiz do desvio histórico de ITIP: estimar sem entender a complexidade real.

## Processo
1. **Diagnóstico técnico (pré-projeto)** — antes de qualquer número:
   - qualidade e volume dos dados;
   - dependências externas (APIs de terceiros — ver caso BRZ);
   - complexidade de integração e, em CD, de deploy;
   - escopo: fechado ou DSaaS? (dimensiona diferente).
2. **Estimar por faixas** — otimista / provável / pessimista por etapa, não um número
   único. Soma das etapas = duração total (etapas sequenciais).
3. **Marcar os riscos** — todo risco não-controlado (API de terceiro, custo de cloud)
   vira buffer explícito, não surpresa.
4. **Registrar** a estimativa e as premissas em `projetos/<nome>/decisoes/`.

> Regra: deploy (CD) e dashboard em BI (ED) são as etapas historicamente
> subdimensionadas. Nunca estime essas por baixo.
