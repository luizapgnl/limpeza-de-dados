# 🧹 Limpeza de planilha de demandas

Script em Python que organiza uma planilha bagunçada e gera um resumo. Projeto de estudo com dados fictícios.

## O que ele faz

- Tira espaços sobrando
- Padroniza nomes, status e datas (dd/mm/aaaa)
- Deixa vazias as datas que não existem (como 31/02)
- Remove linhas sem título e duplicadas (mesmo título, solicitante e prazo)
- Gera `dados_limpos.csv` e `resumo.txt`

## Como rodar

```
python limpar.py
```

Precisa só do Python 3, sem instalar bibliotecas.

