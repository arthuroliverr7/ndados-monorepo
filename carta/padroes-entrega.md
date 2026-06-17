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
Python (Pandas, BeautifulSoup, Selenium, boto3, scikit-learn), SQL, Power BI,
cloud (AWS/Azure/GCP), data lake/warehouse/lakehouse.

## Pré-projeto (diagnóstico técnico) — regra nova
Toda proposta de ED e CD inclui uma etapa de diagnóstico técnico **antes** de fechar
cronograma: avalia qualidade dos dados, dependências externas e complexidade de
integração. Não aumenta custo para o cliente; reduz desvio de ITIP.
