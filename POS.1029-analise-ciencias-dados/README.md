# POS.1029 — Análise e Ciência de Dados

Material da disciplina coletado do AVA (Moodle, curso 2698) em 2026-12-20 e montado em Jupyter Notebooks.

| Pasta | O que tem |
|---|---|
| `Unidade-1/` … `Unidade-5/` | Uma pasta por aula (`aula-01` … `aula-17`) com `conteudo.ipynb` (livro + apostila + slides), `exercicios.ipynb` (exemplos e laboratórios) e `atividades.ipynb` (o que é avaliado), mais os notebooks e dados originais dos pacotes do professor. `README.md` de cada unidade resume as aulas. |
| `Unidade-1/_anterior/`, `Unidade-2/_anterior/` | Suas pastas antigas dessas unidades (anotações e entregas), sem alteração. |
| `notebooklm/` | Material montado para o NotebookLM (notebooklm-py). |
| `raw-data/` | Coletas brutas do AVA (HTML, PDFs, slides, ZIPs) e cache de conversão — **fora do git** (`.gitignore`). |
| `montar.py` | Gera as pastas `Unidade-N/aula-NN/` a partir da coleta mais recente em `raw-data/coleta-AAAA-MM-DD/`. |

A seção "Avaliação Final" do AVA não tinha material em 2026-12-20.

Regerar: `python3 -I montar.py --force` (sobrescreve os notebooks gerados). PDFs e slides sem cache em `raw-data/_docling/` são convertidos pelo script em `$TO_MD` (padrão `~/.claude/scripts/to-md.py`, docling).
