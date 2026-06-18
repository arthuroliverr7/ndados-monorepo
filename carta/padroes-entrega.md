# Padrões de entrega NDados (transversal)

## Tipos de escopo
- **Escopo Fechado** (mais comum): etapas, soluções e cronograma definidos. Reuniões
  com o comercial mapeiam tudo antes da proposta.
- **Escopo Aberto / DSaaS**: "assinatura mensal"; analistas sob demanda, sem cronograma
  fixo; exige acompanhamento contínuo.
> O especialista deve dimensionar diferente conforme o escopo.

## Camadas de dados (ED)
- **Bronze**: dados brutos. **Prata**: levemente tratados. **Ouro**: prontos para
  consumo (BI, modelo, agente).

## Métricas que o núcleo acompanha
- **ITIP de Venda / ITIP Real** — valor por tempo de projeto, prometido vs executado.
  Desvio grande = dimensionamento ruim.
- **Taxa de execução** — tempo real / tempo previsto. >100% = atrasou.
- **Taxa de atraso** — % de projetos entregues fora do prazo.
- **Taxa de fidelização / retenção** — % que gera 2º contrato. Gargalo do núcleo.
- **NPS Experiência / NPS Resultado / CSAT** — satisfação.

## Stack técnico padrão
Organizado por etapa do projeto (carregado sob demanda, não no CLAUDE.md):

- **Linguagens base:** Python (principal) e SQL.
- **Extração / coleta:** Selenium, Scrapy, BeautifulSoup (web scraping e fontes não
  estruturadas, conforme a complexidade da fonte).
- **Processamento:** Pandas (cabe em memória) e PySpark (distribuído, grandes volumes,
  tipicamente sobre Databricks).
- **Plataforma / orquestração em cloud:** Databricks (processamento e colaboração);
  AWS — Glue (ETL gerenciado), Lambda (serverless), EC2 (VMs); Azure — Functions
  (serverless). As três clouds (AWS/Azure/GCP) conforme a demanda do cliente, sobre
  arquitetura em camadas (bronze/prata/ouro — data lake/warehouse/lakehouse).
- **Modelagem (CD):** scikit-learn (modelos preditivos clássicos) e MLflow
  (versionamento de experimentos, rastreio de métricas e registro de modelos — peça
  central para que o deploy seja rastreável e validável contra baseline).
- **Visualização / entrega:** Matplotlib (base de plotagem), Seaborn (gráficos
  estatísticos da EDA, sobre o Matplotlib), Plotly (gráficos interativos para
  exploração e apresentação), Power BI (dashboards de entrega final).

## Pré-projeto (diagnóstico técnico) — regra nova
Toda proposta de ED e CD inclui uma etapa de diagnóstico técnico **antes** de fechar
cronograma: avalia qualidade dos dados, dependências externas e complexidade de
integração. Não aumenta custo para o cliente; reduz desvio de ITIP.
