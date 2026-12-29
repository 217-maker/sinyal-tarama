import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Sinyal Tarama", layout="centered")
st.title("📈 BIST Teknik AL Tarayıcı")

hisseler = ["THYAO.IS", "ASELS.IS", "KCHOL.IS", "AKBNK.IS", "EREGL.IS", 
            "BIMAS.IS", "TUPRS.IS", "SISE.IS", "SAHOL.IS", "YKBNK.IS"]

rsi_sinir = st.slider("Maksimum RSI Değeri", 20, 70, 45)
stok_sinir = st.slider("Maksimum Stokastik RSI", 10, 80, 35)

# Saf Pandas ile İndikatör Hesaplama Fonksiyonları
def indikatörleri_ekle(df):
    close = df["Close"]
    
    # SMA 20 ve EMA 50
    df["SMA20"] = close.rolling(window=20).mean()
    df["EMA50"] = close.ewm(span=50, adjust=False).mean()
    
    # RSI (14)
    delta = close.diff()
    gain = (delta.where(delta > 0, 0)).ewm(alpha=1/14, adjust=False).mean()
    loss = (-delta.where(delta < 0, 0)).ewm(alpha=1/14, adjust=False).mean()
    rs = gain / loss
    df["RSI"] = 100 - (100 / (1 + rs))
    
    # Stokastik RSI (14)
    min_rsi = df["RSI"].rolling(window=14).min()
    max_rsi = df["RSI"].rolling(window=14).max()
    df["STOCH_K"] = ((df["RSI"] - min_rsi) / (max_rsi - min_rsi)) * 100
    
    # MACD (12, 26, 9)
    ema12 = close.ewm(span=12, adjust=False).mean()
    ema26 = close.ewm(span=26, adjust=False).mean()
    df["MACD"] = ema12 - ema26
    df["MACD_SIGNAL"] = df["MACD"].ewm(span=9, adjust=False).mean()
    
    return df

if st.button("Taramayı Başlat", use_container_width=True):
    sonuclar = []
    ilerleme = st.progress(0)
    
    for i, hisse in enumerate(hisseler):
        try:
            df = yf.download(hisse, period="6mo", interval="1d", progress=False)
            if df.empty or len(df) < 50:
                continue
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)

            df = indikatörleri_ekle(df)

            son = df.iloc[-1]
            onceki = df.iloc[-2]

            # AL Koşulları
            kosul_rsi = son["RSI"] < rsi_sinir
            kosul_ema = son["Close"] > son["EMA50"]
            kosul_macd = (onceki["MACD"] < onceki["MACD_SIGNAL"]) and (son["MACD"] > son["MACD_SIGNAL"])

            if kosul_rsi and kosul_ema:
                sonuclar.append({
                    "Hisse": hisse.replace(".IS", ""),
                    "Fiyat": round(son["Close"], 2),
                    "RSI": round(son["RSI"], 1),
                    "StokRSI": round(son["STOCH_K"], 1),
                    "MACD Kesişim": "Evet" if kosul_macd else "Hayır"
                })
        except Exception:
            pass
        ilerleme.progress((i + 1) / len(hisseler))

    if sonuclar:
        st.success(f"{len(sonuclar)} hisse bulundu!")
        st.dataframe(pd.DataFrame(sonuclar), use_container_width=True, hide_index=True)
    else:
        st.warning("Kriterlere uyan hisse bulunamadı.")
