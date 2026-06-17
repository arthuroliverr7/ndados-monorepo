---
name: eda-checklist
description: >
  Roteiro de análise exploratória (EDA) padronizado do NDados, para a etapa de
  Diagnóstico Estratégico de Dados. Use no início de um projeto de CD, antes de
  qualquer modelagem.
---

# EDA — Diagnóstico Estratégico de Dados

A EDA do NDados não é "plotar gráficos": é responder a uma pergunta de negócio.

## Processo
1. **Pergunta de negócio primeiro.** Escreva a pergunta do cliente antes de abrir os
   dados (ex.: "por que perdemos clientes no segmento X?").
2. **Leitura descritiva** — o que os dados mostram (distribuições, faltantes, outliers).
3. **Diagnóstico causal** — por que os padrões existem (hipóteses testáveis).
4. **Qualidade dos dados** — nulos, duplicados, inconsistência; registre o que
   compromete a confiabilidade.
5. **Saída** — diagnóstico com hipóteses validadas + prioridades + próximo passo
   (não um notebook solto).

## Erros comuns a evitar
- Não tratar nulos/outliers antes da análise (distorce conclusão).
- Correlacionar variáveis mal escolhidas e concluir o que não está lá.
