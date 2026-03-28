import streamlit as st
import pandas as pd

st.title("Dashboard de Vendas")


df = pd.read_csv("vendas.csv", encoding="utf-8-sig")


st.subheader("Dados de Vendas")
st.write(df)


total = df["valor"].sum()
st.subheader("Total de Vendas")
st.write(f"R$ {total:.2f}")


st.subheader("Vendas por Produto")
vendas_produto = df.groupby("produto")["valor"].sum()
st.bar_chart(vendas_produto)

