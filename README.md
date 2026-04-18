# 🍎 Apple (AAPL) Stock Price Prediction

Bu proje, Apple şirketinin geçmiş hisse senedi verilerini analiz ederek gelecek dönem fiyat trendlerini tahmin etmek amacıyla geliştirilmiş bir **Zaman Serisi Analizi (Time Series Analysis)** çalışmasıdır.

## 🎯 Projenin Amacı
Apple'ın 2014-2017 yılları arasındaki haftalık hisse verilerini (Açılış, Kapanış, En Yüksek, En Düşük, Hacim) kullanarak, yapay zeka yardımıyla gelecekteki fiyat hareketlerini öngörmek. Model, geçmişteki trendleri öğrenerek yatırımcılara veya analistlere veri odaklı bir bakış açısı sunmayı hedefler.

## 🧠 Kullanılan Teknoloji ve Modeller
- **AutoTS (Automated Time Series):** En iyi tahmin algoritmasını (ARIMA, ETS, Prophet vb.) otomatik olarak seçen gelişmiş bir kütüphane kullanılmıştır.
- **Python:** Veri işleme ve modelleme dili.
- **Streamlit:** Modelin tahminlerini görselleştiren ve kullanıcıya sunan web arayüzü.

## 📊 Veri Seti Hakkında
Model şu verilerle eğitilmiştir:
- **Date:** Haftalık kayıt tarihi.
- **Close:** Kapanış fiyatı (Hedef değişken).
- **Volume:** İşlem hacmi.
- **Open/High/Low:** Haftalık fiyat aralıkları.

## 🚀 Nasıl Çalıştırılır?

### 1. Gereksinimleri Yükleyin
İlk olarak gerekli kütüphaneleri bilgisayarınıza kurun:
```bash
pip install -r requirements.txt
```

### 2. Uygulamayı Başlatın
Streamlit arayüzünü çalıştırmak için şu komutu kullanın:
```bash
streamlit run app.py
```

## 📈 Uygulama Özellikleri
- **Tahmin Tablosu:** Modelin gelecek 10 hafta için ürettiği fiyat beklentileri.
- **Görsel Analiz:** Tahmin edilen fiyatların zaman içindeki değişimini gösteren çizgi grafik.
- **Trend Analizi:** Apple hissesinin geçmişteki yükseliş ve durağanlık dönemlerinin yorumlanması.

  NOT: Yatırım Tavsiyesi Değildir!
