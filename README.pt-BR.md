# LLM QA Lab

LLM QA Lab e um avaliador deterministico para assistentes de atendimento com IA.

## Problema

Fluxos de atendimento com IA costumam funcionar bem em demo, mas podem regredir quando prompts mudam. Este projeto cria uma camada repetivel de QA para fatos obrigatorios, afirmacoes proibidas, regras de escalonamento e comparacao entre versoes de prompt.

## Fluxo de Demonstracao

```bash
python -m llm_qa_lab.cli examples/support_cases.json --answer "I can check price and availability with a human specialist." --report report.md
```

## Arquitetura

- `models.py` define casos e resultados de avaliacao.
- `evaluator.py` pontua respostas com regras deterministicas.
- `report.py` cria relatorios Markdown para revisao.
- `cli.py` executa os casos localmente sem exigir credenciais de modelo.

## Stack

Python 3.14, biblioteca padrao, unittest, fixtures JSON e uma estrutura preparada para futuros provedores compativeis com OpenAI.

## Como Rodar

```bash
cd LLM-QA-Lab
python -m unittest discover -s tests -v
```

## O Que Este Projeto Demonstra

- Avaliacao de IA aplicada alem de demos de chatbot
- Pensamento de regressao de prompts
- Regras de seguranca para atendimento
- Testes offline sem credenciais externas
- Relatorios claros para revisao tecnica e de negocio

## Roadmap

- Adicionar adaptadores de provedores.
- Armazenar historico em SQLite.
- Adicionar suporte a YAML.
- Adicionar relatorios de tendencia de score.

Veja tambem: [README em ingles](README.md).
