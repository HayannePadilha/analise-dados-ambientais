# Análise de Dados Ambientais

Este projeto realiza a análise de dados ambientais simulados do Pantanal, incluindo temperatura, nível do rio e índice de vegetação (NDVI).

---

## Objetivo

O objetivo do projeto é praticar:

- Leitura de dados com Python
- Tratamento de valores ausentes
- Cálculo de estatísticas descritivas
- Geração de gráficos para análise de dados
- Organização de projeto em módulos

---

## Estrutura do Projeto

projeto/
│
├── data/
│ └── dados_pantanal.csv
│
├── src/
│ ├── main.py
│ ├── processamento.py
│ └── visualizacao.py
│
├── outputs/
│ └── graficos/
│
├── venv/
└── README.md


---

## Tecnologias Utilizadas

- Python 3
- Pandas
- Matplotlib
- Seaborn

---

## Como Executar o Projeto

Abra o terminal ou PowerShell.

### 1. Criar ambiente virtual


python3 -m venv venv



### 2. Ativar ambiente virtual

No Linux/macOS:


source venv/bin/activate


No Windows:

venv\Scripts\activate


### 3. Instalar dependências


pip install pandas matplotlib seaborn


### 4. Executar o projeto

python src/main.py



---

## Resultados

O programa gera:

  - Estatísticas dos dados (média, mínimo e máximo)
  - Gráficos de:
  - Temperatura
  - Nível do rio
  - NDVI

Os gráficos são salvos na pasta:

outputs/graficos/


---

## Aprendizados

Este projeto demonstra:

- Manipulação de dados com Pandas
- Visualização de dados com Matplotlib e Seaborn
- Estruturação de projetos em Python

---

## Hayanne Rosa Padilha

