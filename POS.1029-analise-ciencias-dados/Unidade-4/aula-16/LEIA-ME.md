# Aula 16 — Laboratório: Regressão e Agrupamento

Especialização em Ciência de Dados · Análise e Ciência de Dados · IFRN
Unidade 4 — Aprendizado de Máquina Aplicado (terceira aula)

## Conteúdo do pacote

| Arquivo | O que é |
|---|---|
| `Aula16_Regressao_Agrupamento_Laboratorio.ipynb` | **Laboratório guiado**, já executado. Parte A: regressão linear e Ridge para o custo de um plano de saúde (baseline, coeficientes, resíduos, interação, caminho da Ridge, poucos dados × polinômio, `RidgeCV`). Parte B: K-Means com clientes de um shopping (cotovelo, silhueta, perfis, diagrama de silhueta, PCA 2D) |
| `Aula16_Exercicio_Pratico.ipynb` | **Exercício prático (treino, não é entregue)**: regressão e agrupamento com o dataset *Fish Market*, em 10 passos com o resultado esperado em cada um |
| `Aula16_Exercicio_Gabarito.ipynb` | gabarito comentado do exercício, já executado |
| `dados/insurance.csv` | Parte A — `insurance.csv` do Kaggle |
| `dados/Mall_Customers.csv` | Parte B — `Mall_Customers.csv` do Kaggle |
| `dados/Fish.csv` | exercício — `Fish.csv` do Kaggle |
| `figuras/` | gráficos exportados pelo laboratório |
| `requirements.txt` | bibliotecas necessárias (scikit-learn 1.4 ou mais recente) |

## Origem dos dados (Kaggle)

* **Medical Cost Personal Datasets** — https://www.kaggle.com/datasets/mirichoi0218/insurance — 1.338 beneficiários de plano de saúde (EUA): idade, sexo, IMC, filhos, fumante, região e custo anual (US$).
* **Mall Customer Segmentation Data** — https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python — 200 clientes: sexo, idade, renda anual (mil US$) e escore de gastos (1–100).
* **Fish Market** — https://www.kaggle.com/datasets/aungpyaeap/fish-market — 159 peixes de 7 espécies: peso e cinco medidas do corpo.

Para baixar você mesmo: crie uma conta gratuita no Kaggle, abra a página do dataset, clique em **Download** e copie o CSV para a pasta `dados/`. Os registros são anônimos.

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook                  # ou abra a pasta no VS Code (extensões Python e Jupyter)
```

Abra os notebooks **a partir desta pasta** (os caminhos `dados/...` são relativos).
