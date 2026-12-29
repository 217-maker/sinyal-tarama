import streamlit as st
import yfinance as yf
import pandas as pd
import pandas_ta as ta

st.set_page_config(page_title="Sinyal Tarama", layout="centered")
st.title("📈 BIST Teknik AL Tarayıcı")

hisseler = ["THYAO.IS", "ASELS.IS", "KCHOL.IS", "AKBNK.IS", "EREGL.IS", 
            "BIMAS.IS", "TUPRS.IS", "SISE.IS", "SAHOL.IS", "YKBNK.IS"]

rsi_sinir = st.slider("Maksimum RSI Değeri", 20, 70, 45)
stok_sinir = st.slider("Maksimum Stokastik RSI", 10, 80, 35)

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

            df["RSI"] = ta.rsi(df["Close"], length=14)
            df["EMA50"] = ta.ema(df["Close"], length=50)
            df["SMA20"] = ta.sma(df["Close"], length=20)
            
            macd = ta.macd(df["Close"])
            df["MACD"] = macd["MACD_12_26_9"]
            df["MACD_SIGNAL"] = macd["MACDs_12_26_9"]
            
            stoch = ta.stochrsi(df["Close"])
            df["STOCH_K"] = stoch["STOCHRSIk_14_14_3_3"]

            son = df.iloc[-1]
            onceki = df.iloc[-2]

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
