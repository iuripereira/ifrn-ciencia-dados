# Aula 17 — Dashboards, Storytelling com Dados / Ética, Privacidade e Viés

Especialização em Ciência de Dados · Análise e Ciência de Dados · IFRN
Unidade 5 — Comunicação de Resultados e Ética

## Conteúdo do pacote

| Arquivo | O que é |
|---|---|
| `Aula17_A_Storytelling_Dashboard.ipynb` | **Parte A**, já executada: de onde vêm as emissões de CO₂ do Brasil? Tufte (*data-ink*, *lie factor*), antes × depois, história em três atos, dashboard e relatório técnico |
| `app_dashboard_co2.py` | **Dashboard em Streamlit** (rode com `streamlit run app_dashboard_co2.py`) |
| `Aula17_B_Etica_Privacidade_Vies.ipynb` | **Parte B**, já executada: estudo de caso COMPAS — LGPD na prática (minimização, pseudonimização, k-anonimato), auditoria de viés racial e de gênero, calibração × taxas de erro, modelo sem a variável raça (*proxies*) e responsabilidade |
| `Aula17_Exercicio_Pratico.ipynb` | **Exercício prático (treino, não é entregue)**: uma história com os dados da Indonésia e uma auditoria do COMPAS por faixa etária, em 10 passos com resultado esperado |
| `Aula17_Exercicio_Gabarito.ipynb` | gabarito comentado do exercício |
| `dados/owid_co2_selecao.csv` | recorte do Our World in Data (16 países/agregados, 1950–2023) |
| `dados/owid_co2_paises_2023.csv` | todos os países em 2023 (para rankings) |
| `dados/compas_minimizado.csv` | dados da ProPublica **minimizados**: sem nome, data de nascimento e números de processo |
| `figuras/` | gráficos exportados e a tela do dashboard |
| `requirements.txt` | bibliotecas necessárias |

## Origem dos dados

* **Our World in Data — CO₂ and Greenhouse Gas Emissions** — https://github.com/owid/co2-data (arquivo `owid-co2-data.csv`). Licença **CC BY 4.0**: uso livre com atribuição ("Our World in Data / Global Carbon Project"). O pacote traz só um recorte.
* **ProPublica — COMPAS Recidivism Risk Score Data and Analysis** — https://github.com/propublica/compas-analysis (arquivo `compas-scores-two-years.csv`). Reportagem: Angwin, Larson, Mattu e Kirchner, *Machine Bias*, ProPublica, 2016. O arquivo original contém nomes e datas de nascimento (registros públicos da Flórida); **por minimização, o pacote traz apenas 15 colunas** necessárias para a aula. O campo `id` ainda permite religar ao original: o arquivo é **pseudonimizado**, não anonimizado.

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook                  # notebooks
streamlit run app_dashboard_co2.py   # dashboard (abre em http://localhost:8501)
```

Abra os notebooks e o app **a partir desta pasta** (os caminhos `dados/...` são relativos).
