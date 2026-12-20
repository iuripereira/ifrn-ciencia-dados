# Aula 13 — Projeto AED: Análise de Dataset Real

Especialização em Ciência de Dados · Análise e Ciência de Dados · IFRN
Unidade 3 — Análise Exploratória de Dados e Visualização (Avaliação da Unidade 3)

## Conteúdo do pacote

| Arquivo | O que é |
|---|---|
| `Aula13_Exemplo_Projeto_AED.ipynb` | **Exemplo comentado de Projeto AED**, já executado: aluguéis de 10.692 anúncios em 5 cidades brasileiras (Kaggle) — diagnóstico, limpeza justificada, estatística descritiva, 7 visualizações com leitura, conclusões e exportação |
| `Aula13_Projeto_AED_Modelo.ipynb` | **Notebook-modelo do seu projeto** — seções, instruções e checklist. Use-o para o seu dataset |
| `dados/houses_to_rent_v2.csv` | dados do exemplo (o `houses_to_rent_v2.csv` do Kaggle) |
| `saida/` | dataset limpo e dicionário de dados gerados pelo exemplo |
| `figuras/` | gráficos exportados pelo exemplo (inclui um gráfico interativo do Plotly em HTML) |
| `requirements.txt` | bibliotecas necessárias |

## Origem dos dados do exemplo

**Brazilian houses to rent** — https://www.kaggle.com/datasets/rubenssjr/brasilian-houses-to-rent
Anúncios de aluguel (2020) em São Paulo, Rio de Janeiro, Belo Horizonte, Porto Alegre e Campinas. Licença indicada na página do Kaggle: CC0. Sem dados pessoais.

## Entrega do Projeto AED

Envie na tarefa do Moodle um `.zip` com o seu notebook executado, os dados (ou o link para baixá-los, se passarem de 20 MB), o dataset limpo e o dicionário de dados. Enunciado completo, critérios e prazo: apostila (Parte III) e tarefa no Moodle. **Use um dataset diferente do exemplo e dos datasets das aulas.**

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook                  # ou abra a pasta no VS Code (extensões Python e Jupyter)
```

Abra os notebooks **a partir desta pasta** (os caminhos `dados/...` são relativos).
