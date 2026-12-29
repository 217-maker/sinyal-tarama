import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Sinyal Tarama", layout="centered")
st.title("📈 BIST Çoklu Zaman AL Tarayıcı")

# TradingView Tarzı Zaman Dilimi Seçim Butonları
zaman_secimi = st.radio(
    "Zaman Aralığı Seçin:",
    options=["15 Dakika", "1 Saat", "4 Saat", "Günlük", "Haftalık"],
    index=3,  # Varsayılan olarak "Günlük" seçili gelir
    horizontal=True
)

# Seçilen zamana göre veri çekme ayarları
zaman_ayarlari = {
    "15 Dakika": {"interval": "15m", "period": "1mo"},
    "1 Saat":    {"interval": "1h",  "period": "3mo"},
    "4 Saat":    {"interval": "1h",  "period": "6mo"}, # 1h çekip 4h'ye dönüştüreceğiz
    "Günlük":    {"interval": "1d",  "period": "1y"},
    "Haftalık":  {"interval": "1wk", "period": "2y"}
}

hisseler = [
    "AEFES.IS", "AKBNK.IS", "ALARK.IS", "ARCLK.IS", "ASELS.IS", "ASTOR.IS",
    "BIMAS.IS", "BRSAN.IS", "DOAS.IS", "EKGYO.IS", "ENKAI.IS", "EREGL.IS",
    "FROTO.IS", "GARAN.IS", "GUBRF.IS", "HEKTS.IS", "ISCTR.IS", "KCHOL.IS",
    "KONTR.IS", "KOZAL.IS", "KRDMD.IS", "MGROS.IS", "ODAS.IS", "OYAKC.IS",
    "PETKM.IS", "PGSUS.IS", "SAHOL.IS", "SASA.IS", "SISE.IS", "TCELL.IS",
    "THYAO.IS", "TOASO.IS", "TUPRS.IS", "YKBNK.IS"
]

col1, col2 = st.columns(2)
with col1:
    min_degisim = st.number_input("Günlük Min Değişim (%)", value=0.0, step=0.5)
with col2:
    max_degisim = st.number_input("Günlük Max Değişim (%)", value=6.0, step=0.5)

def indikatörleri_ekle(df):
    close = df["Close"]
    
    # RSI (14)
    delta = close.diff()
    gain = (delta.where(delta > 0, 0)).ewm(alpha=1/14, adjust=False).mean()
    loss = (-delta.where(delta < 0, 0)).ewm(alpha=1/14, adjust=False).mean()
    rs = gain / loss
    df["RSI"] = 100 - (100 / (1 + rs))
    
    # Stokastik RSI (14, 14, 3, 3)
    min_rsi = df["RSI"].rolling(window=14).min()
    max_rsi = df["RSI"].rolling(window=14).max()
    stoch_raw = ((df["RSI"] - min_rsi) / (max_rsi - min_rsi)) * 100
    df["STOCH_K"] = stoch_raw.rolling(window=3).mean()
    df["STOCH_D"] = df["STOCH_K"].rolling(window=3).mean()
    
    # MACD (12, 26, 9)
    ema12 = close.ewm(span=12, adjust=False).mean()
    ema26 = close.ewm(span=26, adjust=False).mean()
    df["MACD"] = ema12 - ema26
    df["MACD_SIGNAL"] = df["MACD"].ewm(span=9, adjust=False).mean()
    
    return df

if st.button(f"{zaman_secimi} Taramayı Başlat", use_container_width=True):
    sonuclar = []
    ilerleme = st.progress(0)
    ayar = zaman_ayarlari[zaman_secimi]
    
    for i, hisse in enumerate(hisseler):
        try:
            # 1. Günlük değişim yüzdesini her zaman doğru hesaplamak için son 5 günlük veriyi çek
            df_gunluk = yf.download(hisse, period="5d", interval="1d", progress=False)
            if isinstance(df_gunluk.columns, pd.MultiIndex):
                df_gunluk.columns = df_gunluk.columns.get_level_values(0)
            if len(df_gunluk) < 2:
                continue
            gunluk_degisim = ((df_gunluk["Close"].iloc[-1] - df_gunluk["Close"].iloc[-2]) / df_gunluk["Close"].iloc[-2]) * 100

            # Günlük değişim %0 ile %6 arasında değilse diğer hesaplamaları yapmadan hızlıca geç
            if not (min_degisim <= gunluk_degisim <= max_degisim):
                ilerleme.progress((i + 1) / len(hisseler))
                continue

            # 2. Seçilen zaman aralığına göre teknik analiz verisini çek
            df = yf.download(hisse, period=ayar["period"], interval=ayar["interval"], progress=False)
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)

            # Eğer "4 Saat" seçildiyse, 1 saatlik mumları 4 saatlik mumlara dönüştür
            if zaman_secimi == "4 Saat":
                df = df.resample("4h").agg({
                    "Open": "first",
                    "High": "max",
                    "Low": "min",
                    "Close": "last",
                    "Volume": "sum"
                }).dropna()

            if df.empty or len(df) < 40:
                continue

            df = indikatörleri_ekle(df)

            son = df.iloc[-1]
            onceki = df.iloc[-2]

            # AL Koşulları (Seçilen zaman dilimine göre)
            kosul_stoch = (onceki["STOCH_K"] < onceki["STOCH_D"]) and (son["STOCH_K"] > son["STOCH_D"])
            kosul_macd = (onceki["MACD"] < onceki["MACD_SIGNAL"]) and (son["MACD"] > son["MACD_SIGNAL"])

            if kosul_stoch and kosul_macd:
                sonuclar.append({
                    "Hisse": hisse.replace(".IS", ""),
                    "Fiyat": round(son["Close"], 2),
                    "Günlük %": round(gunluk_degisim, 2),
                    "Stok K": round(son["STOCH_K"], 1),
                    "RSI": round(son["RSI"], 1)
                })
        except Exception:
            pass
        ilerleme.progress((i + 1) / len(hisseler))

    if sonuclar:
        st.success(f"[{zaman_secimi}] periyodunda {len(sonuclar)} hisse bulundu!")
        st.dataframe(pd.DataFrame(sonuclar), use_container_width=True, hide_index=True)
    else:
        st.warning(f"[{zaman_secimi}] periyodunda tüm şartları sağlayan hisse bulunamadı.")
