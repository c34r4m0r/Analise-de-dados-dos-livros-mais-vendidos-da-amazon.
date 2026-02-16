import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Análise de Dados - Livros", page_icon="📚", layout="wide")
st.title("Análise de Dados - Livros")
df_reviews = pd.read_csv("datasets/customer reviews.csv")
df_top100_books = pd.read_csv("datasets/Top-100 Trending Books.csv")

book = df_top100_books ["book title"].unique()
book= st.sidebar.selectbox("Select a book", book)
df_book = df_top100_books[df_top100_books ["book title"] == book] 
df_reviews_f = df_reviews[df_reviews ["book name"] == book] 

book_title = df_book ["book title"].iloc[0]
book_genre = df_book ["genre"].iloc[0]
book_price = f"$ {df_book ['book price'].iloc[0]}"
book_year = df_book ["year of publication"].iloc[0]
book_rating = df_book ["rating"].iloc[0]

st.title(book_title)
st.subheader(book_genre)

col1, col2, col3 = st.columns(3)
col1.metric("price",book_price)
col2.metric("year",book_year)
col3.metric("rating",book_rating)

st.divider() 

df_reviews_f

for row in df_reviews_f.values:
    messege = st.chat_message(f"{row[4]}")
    messege.write(f"**{row[2]}**")
    messege.write(row[5])