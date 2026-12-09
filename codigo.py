# Passo a passo
# python -m streamlit run codigo.py
# 1: Título - Sistema de Vendas
# 2: Seção Cadastrar Vendas
    # Campo Data
    # Campo Vendedor - Henrique, Otávio, Luiz
    # Campo Produto - Notebook, Fone, Celular
    # Campo Quantidade
    # Campo Valor
# Botao Cadastrar Venda
    # Quando eu clicar no botao --> Adicionar a venda na tabela de vendas
# 3: Seção Vendas Cadastradas
    # Tabela com as vendas
# 4: Seção Dashboard
    # Card Métrica --> Faturamento Total
    # Grafico de barra --> Venda por vendedor
    # Gráfico de Pizza --> Venda por produto
# streamlit
# pandas
# plotly
# pip install streamlit pandas plotly

from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px

# Carregar a base de vendas
arquivo_vendas = Path(__file__).with_name('vendas.csv')
tabela_vendas = pd.read_csv(arquivo_vendas)

st.write('# Sistema de Vendas')

# Seção de Cadastro de Vendas


st.sidebar.write('## Cadastrar Vendas')
data = st.sidebar.date_input('Data')
vendedor = st.sidebar.selectbox('Vendedor', ['Pedro', 'João', 'Marcos'])
produto = st.sidebar.selectbox('Produto', ['Notebook', 'Fone', 'Celular'])
quantidade = st.sidebar.number_input('Quantidade', step=1)
valor = st.sidebar.number_input('Valor')
botao_cadastrar = st.sidebar.button('Cadastrar Venda')
botao_deletar = st.sidebar.button('Deletar Venda')

# Lógica de cadastro
if botao_cadastrar:
    nova_venda = [str(data), vendedor, produto, quantidade, valor]
    ultima_linha = len(tabela_vendas) # 124 linhas
    tabela_vendas.loc[ultima_linha] = nova_venda
    tabela_vendas.to_csv(arquivo_vendas, index=False)
    st.success('Venda cadastrada!')
    
if botao_deletar:
    tabela_vendas = tabela_vendas.drop(tabela_vendas.index[-1])
    tabela_vendas.to_csv(arquivo_vendas, index=False)
    st.warning('Última Venda Deletada!')
    
# Seção de vizualizar as vendas
st.write('## Vendas Cadastradas')
st.dataframe(tabela_vendas)

# Seção de Dashboard
st.write('## Dashboard')

# Card Métrica --> Faturamento Total
faturamento = tabela_vendas['valor'].sum()
st.metric('Faturamento Total', f' R$ {faturamento:.2f}')

# Grafico de barra --> Venda por vendedor
grafico1 = px.bar(tabela_vendas, x='vendedor', y='valor', color='produto')
st.plotly_chart(grafico1)

# Gráfico de Pizza --> Venda por produto
grafico2 = px.pie(tabela_vendas, names='produto', values='valor', hole=0.5)
st.plotly_chart(grafico2)
