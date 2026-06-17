# Checklist operacional de deploy (referência)

> Aberto sob demanda pela skill deploy-modelo. Não carregar por padrão.

## Pré-deploy
- [ ] Baseline de negócio documentado e aceito pelo cliente
- [ ] Dados de produção têm o mesmo schema do treino (drift checado)
- [ ] Pré-processamento empacotado junto do modelo (sem etapa "manual" perdida)
- [ ] Dependências fixadas (requirements/lockfile)
- [ ] Segredos fora do código (variáveis de ambiente)

## Deploy
- [ ] Forma de servir definida: API (FastAPI/Lambda), batch agendado, ou integração BI
- [ ] Cloud do cliente mapeada (AWS/Azure/GCP) e custo estimado
- [ ] Rollback possível (versão anterior disponível)

## Pós-deploy
- [ ] Métrica de negócio medida contra baseline
- [ ] Observabilidade mínima (log de previsões, alerta de erro/drift)
- [ ] Roadmap de retreinamento proposto ao cliente
- [ ] Decisão registrada em decisoes/
