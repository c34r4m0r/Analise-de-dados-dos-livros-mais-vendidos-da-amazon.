import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Análise de Dados - Livros", page_icon="📚", layout="wide")
st.title("Análise de Dados - Livros")

df_reviews = pd.read_csv("datasets/customer reviews.csv")
df_top100_books = pd.read_csv("datasets/Top-100 Trending Books.csv")

prince_max = df_top100_books ["book price"].max()
prince_min = df_top100_books ["book price"].min()                             

max_prince = st.sidebar.slider("Prince ranger",prince_min,prince_max,prince_max)
df_books = df_top100_books[df_top100_books["book price"] <= max_prince]
df_books

fig = px.bar(df_books["year of publication"].value_counts())
fig2 = px.histogram(df_books ["book price"])

col1, col2 = st.columns(2)
col1.plotly_chart(fig)
col2.plotly_chart(fig2)