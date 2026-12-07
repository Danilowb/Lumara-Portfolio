# Lumara · Planejador de estudos

Demonstração simples da Lumara IA, projeto de Danilo Ferreira. Informe os tópicos, o número de sessões e o tempo disponível por sessão. O planejador percorre os tópicos na ordem informada e, se sobrarem sessões, monta blocos de revisão e exercícios.

## Rodar localmente

Com Python 3.10 ou superior, na pasta do repositório:

```bash
python -m pip install -r requirements.txt
python -m uvicorn app:app
```

Abra **http://127.0.0.1:8000** para usar o formulário ou **http://127.0.0.1:8000/docs** para testar a API.

**Exemplo:** com SQL e Python, quatro sessões de 30 minutos geram duas sessões de estudo e duas de revisão, totalizando 120 minutos.

Para executar os testes: `python -m unittest -v`.

## Sobre o projeto original

A Lumara IA é uma plataforma de estudos desenvolvida com FastAPI, PostgreSQL, Alembic e microsserviços, com experimentação de RAG para usar materiais de referência nas respostas. A demonstração pública apresenta apenas o fluxo básico de planejamento, com regras fixas. Não usa IA, banco de dados ou credenciais e não publica o código nem o histórico do sistema original.
