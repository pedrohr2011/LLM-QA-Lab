# Arquitetura

O LLM QA Lab separa definicao de casos, pontuacao e relatorio.

1. `EvalCase` descreve cenario, versao do prompt, termos obrigatorios, termos proibidos e expectativa de escalonamento.
2. `evaluate_case` compara uma resposta com checagens deterministicas.
3. `compare_runs` resume regressoes entre versoes de prompt.
4. `build_markdown_report` cria uma trilha compacta de auditoria.

## Fronteiras

- Casos descrevem o comportamento esperado.
- Avaliadores produzem scores e flags.
- Relatorios tornam o resultado legivel para produto e engenharia.

## Tratamento de Falhas

Falhas sao explicitas: termos ausentes, termos proibidos e flags de escalonamento aparecem separados para facilitar a correcao do prompt.
