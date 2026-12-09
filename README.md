# 📊 Sistema de Vendas | Projeto CPDI

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

## 📌 Sobre o Projeto

O **Sistema de Vendas** é uma aplicação web desenvolvida em Python, utilizando o framework Streamlit, com o objetivo de facilitar o gerenciamento, o registro e a análise de vendas.

O projeto foi desenvolvido durante as atividades práticas do **CPDI**, aplicando conhecimentos de programação, manipulação de dados, desenvolvimento de interfaces e criação de dashboards interativos.

A aplicação permite cadastrar vendas, armazenar informações em um arquivo CSV e acompanhar indicadores de desempenho por meio de gráficos interativos.

## 🚀 Funcionalidades

- [x] Cadastro de vendas.
- [x] Registro de data, vendedor, produto, quantidade e valor.
- [x] Visualização das vendas em uma tabela interativa.
- [x] Exclusão da última venda cadastrada.
- [x] Armazenamento persistente em arquivo CSV.
- [x] Cálculo automático do faturamento total.
- [x] Gráfico de barras com vendas por vendedor.
- [x] Gráfico de rosca com vendas por produto.
- [x] Dashboard interativo.

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Finalidade |
|------------|------------|
| Python | Linguagem principal do projeto |
| Streamlit | Desenvolvimento da interface web |
| Pandas | Manipulação e análise de dados |
| Plotly Express | Criação de gráficos interativos |
| CSV | Armazenamento dos registros de vendas |

## 📂 Estrutura do Projeto

```text
Projeto-CPDI/
│
├── codigo.py       # Código principal da aplicação
├── vendas.csv      # Armazenamento dos registros
└── README.md       # Documentação do projeto
```

## ⚙️ Como Executar o Projeto

### 1. Pré-requisitos

- Python instalado.
- Git instalado (opcional).
- Editor de código, como Visual Studio Code.

### 2. Clonar o repositório

```bash
git clone https://github.com/omendesx/Projeto-CPDI.git
```

### 3. Acessar o diretório

```bash
cd Projeto-CPDI
```

### 4. Criar um ambiente virtual (opcional)

```bash
python -m venv .venv
```

Ativar no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Ativar no Linux ou macOS:

```bash
source .venv/bin/activate
```

### 5. Instalar as dependências

```bash
pip install streamlit pandas plotly
```

### 6. Executar a aplicação

```bash
python -m streamlit run codigo.py
```

Após a execução, a aplicação estará disponível no navegador:

```text
http://localhost:8501
```

## 💻 Funcionamento do Sistema

### 📝 Cadastro de Vendas

O cadastro é realizado por meio de um formulário localizado na barra lateral da aplicação.

O formulário possui os seguintes campos:

- **Data:** data em que a venda foi realizada.
- **Vendedor:** responsável pela venda.
- **Produto:** produto comercializado.
- **Quantidade:** quantidade de produtos vendidos.
- **Valor:** valor total registrado para a venda.

Ao clicar em **Cadastrar Venda**, as informações são adicionadas à tabela e armazenadas automaticamente no arquivo CSV.

### 🗑️ Exclusão de Vendas

O botão **Deletar Venda** permite remover o último registro cadastrado, atualizando a tabela e o arquivo CSV.

### 📋 Visualização de Vendas

A seção de vendas cadastradas apresenta uma tabela interativa contendo todos os registros armazenados.

A leitura e a manipulação dessas informações são realizadas utilizando a biblioteca Pandas.

## 📈 Dashboard

O dashboard apresenta indicadores e gráficos que auxiliam na análise das vendas.

### 💰 Faturamento Total

Apresenta a soma dos valores de todas as vendas cadastradas no sistema.

### 📊 Vendas por Vendedor

Gráfico de barras que permite visualizar os valores das vendas por vendedor, diferenciando os produtos por cores.

### 🍩 Vendas por Produto

Gráfico de rosca que apresenta a distribuição dos valores das vendas entre os diferentes produtos comercializados.

## 💾 Armazenamento de Dados

Os registros são armazenados no arquivo `vendas.csv`, permitindo que as informações sejam preservadas mesmo após o encerramento da aplicação.

O arquivo possui a seguinte estrutura:

```csv
data,vendedor,produto,quantidade,valor
```

A leitura dos dados é realizada utilizando:

```python
tabela_vendas = pd.read_csv(arquivo_vendas)
```

O armazenamento das informações é realizado utilizando:

```python
tabela_vendas.to_csv(arquivo_vendas, index=False)
```

## 🧠 Conhecimentos Aplicados

- Lógica de programação.
- Desenvolvimento com Python.
- Manipulação de DataFrames.
- Leitura e escrita de arquivos CSV.
- Desenvolvimento de aplicações web.
- Análise e visualização de dados.
- Construção de dashboards interativos.
- Utilização de bibliotecas externas.
- Persistência de dados.
- Versionamento de código com Git e GitHub.

## 🔮 Melhorias Futuras

- [ ] Implementar edição de vendas.
- [ ] Permitir exclusão de registros específicos.
- [ ] Validar os campos do formulário.
- [ ] Impedir exclusões quando a tabela estiver vazia.
- [ ] Adicionar filtros por data, vendedor e produto.
- [ ] Implementar autenticação de usuários.
- [ ] Integrar com um banco de dados.
- [ ] Exportar relatórios em Excel e PDF.
- [ ] Implementar controle de estoque.
- [ ] Adicionar novos indicadores ao dashboard.
- [ ] Aprimorar a interface da aplicação.

## 🎯 Objetivo Educacional

Este projeto tem como objetivo consolidar os conhecimentos adquiridos durante as atividades do CPDI, proporcionando uma experiência prática no desenvolvimento de aplicações Python voltadas ao gerenciamento e à análise de dados.

## 👨‍💻 Autor

**Otávio Mendes**

Estudante e desenvolvedor em formação, com interesse em desenvolvimento de software, programação e tecnologia.

[![GitHub](https://img.shields.io/badge/GitHub-omendesx-181717?style=for-the-badge&logo=github)](https://github.com/omendesx)

---

<p align="center">
    Desenvolvido por <strong>Otávio Mendes</strong> | Projeto CPDI
</p>