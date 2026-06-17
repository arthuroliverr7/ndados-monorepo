# Engenharia de Dados (ED) — Resumo institucional

**Decisão da carta:** Melhorar.

## O que é
A raiz que alimenta CD e IA: consolida e trata dados. Presente em >90% dos projetos
do núcleo (a menos que o cliente já forneça base limpa).

## Entregáveis
- **ETL/ELT** — extração (CRMs, sites, planilhas, ERPs, BDs), transformação (nulos,
  duplicados, inconsistências), carga (data warehouse / data lake / BI).
- **Armazenamento em cloud** — AWS (Athena, Glue, S3), Azure, GCP. Camadas
  Bronze/Prata/Ouro (ver `padroes-entrega.md`).
- **Orquestração e automação** — pipelines, execução programada, integração de fontes.
- **Governança** — catalogação, documentação padronizada, regras de acesso.

## Números-chave (histórico)
- ~17,6% do faturamento. Ticket médio ~R$19.802. ITIP venda ~R$1.635, real ~R$1.316.
- Taxa de atraso alta (a maior do núcleo). Retenção ~29,3% (a maior), mas em boa parte
  por **entrega incompleta** (dashboard que faltou), não por valor.

## Dores típicas do cliente
Volume de dados tratado na mão → custo de mão de obra, erro humano, "não sei por onde
começar".

## Riscos recorrentes
Integrações externas (APIs de terceiros) e custo de cloud fora do controle do núcleo.
Caso BRZ: 6 semanas vendidas → ~10 meses (mudança de API). Subdimensionamento é o
gargalo central.

## O que "melhorar" significa na prática
Ativar a carta nova (ETL/Armazenamento/Orquestração/Governança), capacitar o time em
cloud desde o onboarding, e exigir **diagnóstico técnico (pré-projeto)** antes de
fechar cronograma.
