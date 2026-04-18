import streamlit as st
import pickle
import pandas as pd
import matplotlib.pyplot as plt

# Sayfa Yapılandırması
st.set_page_config(page_title="Apple Model Analizi", layout="centered")

# 1. Modeli Yükle
@st.cache_resource
def load_model():
    return pickle.load(open('apple_hisse_model.pkl', 'rb'))

model = load_model()

# --- BAŞLIK VE AÇIKLAMA ---
st.title("🍎 Apple Hisse Tahmin Modeli Bilgi Paneli")

st.info("""
**Model Hakkında Genel Bilgi:**
Bu model, Apple (AAPL) şirketinin **2014 ile 2017 yılları arasındaki** haftalık hisse senedi verileri (Açılış, Kapanış, En Yüksek, En Düşük ve Hacim) kullanılarak eğitilmiştir. 

Yapay zeka, bu spesifik tarih aralığındaki fiyat hareketlerini ve trendleri öğrenerek gelecek haftalar için öngörülerde bulunur. 

Not: Yatırım Tavsiyesi Değildir!
""")

# --- TAHMİN ÜRETME ---
if st.button('Model Tahminlerini Göster'):
    # Tahmin nesnesini al
    prediction = model.predict()
    forecast = prediction.forecast
    
    # 2. Açıklama Metni
    st.subheader("📈 Tahmin Sonuçları")
    st.write(f"Aşağıdaki tablo, modelin öğrendiği trendlere dayanarak ürettiği {len(forecast)} haftalık fiyat beklentilerini içermektedir:")
    
    # 3. Tablo Gösterimi
    st.table(forecast)
    
    # 4. Grafik Gösterimi
    st.subheader("📊 Görsel Trend Analizi")
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(forecast.index, forecast.values, color="red", marker="o", linestyle="--", label="Tahmin Edilen Değerler")
    
    # Tarih çakışmasını önleyen düzenleme
    fig.autofmt_xdate()
    
    ax.set_ylabel("Fiyat (USD)")
    ax.legend()
    ax.grid(True, alpha=0.2)
    st.pyplot(fig)

    st.warning("⚠️ Not: Bu tahminler 2017 yılı verileriyle sınırlıdır ve güncel piyasa koşullarını (enflasyon, yeni ürün lansmanları vb.) içermemektedir.")