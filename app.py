import streamlit as st
import pandas as pd

st.set_page_config(page_title="Otel Analiz", layout="centered")

st.title("🏨 Otel Analiz Uygulaması")
st.write("Bu uygulama Streamlit ile başarıyla çalışıyor 🎉")

data = {
    "Otel": ["Otel A", "Otel B", "Otel C"],
    "Fiyat (₺)": [2500, 1800, 3200],
    "Puan": [8.7, 8.2, 9.1]
}

df = pd.DataFrame(data)

st.subheader("📊 Örnek Otel Verileri")
st.dataframe(df)
