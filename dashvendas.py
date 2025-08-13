#importando as bibliotecas
import pandas as pd
import streamlit as st
import plotly.express as px

# Configuração da página
st.set_page_config(layout="wide")

# Carregando os dados
df = pd.read_csv("C:/dashvendas1/supermarket_sales.csv", sep=';', decimal=',')

# Ajustando datas e criando coluna de mês
df['Date'] = pd.to_datetime(df['Date'], format='%d/%m/%Y')  
df = df.sort_values('Date')
df['Month'] = df['Date'].apply(lambda x: str(x.year) + "-" + str(x.month))

# Filtro lateral
month = st.sidebar.selectbox("Selecione o mês:", df['Month'].unique())
df_filtrado = df[df['Month'] == month]

# Layout das colunas
col1, col2 = st.columns(2)
col3, col4, col5 = st.columns(3)

# Gráfico 1: Faturamento por dia
fig_date = px.bar(df_filtrado, x='Date', y='Total',
                  color="City", title="Faturamento por dia")
col1.plotly_chart(fig_date, use_container_width=True)

# Gráfico 2: Faturamento por tipo de produto (corrigido)
prod_total = df_filtrado.groupby('Product line')['Total'].sum().reset_index()
fig_prod = px.bar(
    prod_total,
    x='Total',
    y='Product line',
    color="Product line",
    title="Faturamento por tipo de produto",
    orientation='h'
)
col2.plotly_chart(fig_prod, use_container_width=True)

# Gráfico 3: Faturamento por filial
city_total = df_filtrado.groupby('City')['Total'].sum().reset_index()
fig_city = px.bar(city_total, x='City', y='Total',
                  title="Faturamento por filial")
col3.plotly_chart(fig_city, use_container_width=True)

# Gráfico 4: Faturamento por tipo de pagamento
fig_kind = px.pie(df_filtrado, values="Total", names="Payment",
                  title="Faturamento por tipo de pagamento")
col4.plotly_chart(fig_kind, use_container_width=True)

# Gráfico 5: Avaliação média por filial
city_rating = df_filtrado.groupby('City')['Rating'].mean().reset_index()
fig_rating = px.bar(city_rating, x='City', y='Rating',
                    title="Avaliação por filial")
col5.plotly_chart(fig_rating, use_container_width=True)