import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="Sinyal Tarama", layout="centered")
st.title("📈 BIST Günlük AL Tarayıcı")
st.caption("Kriterler: Stokastik RSI Kesişimi + MACD Kesişimi + %0-%6 Değişim (Günlük)")

# Taranacak hisseler (BIST 30 örneği - İstediğiniz hisseleri ekleyebilirsiniz)
hisseler = [
    "AEFES.IS", "AKBNK.IS", "ALARK.IS", "ARCLK.IS", "ASELS.IS", "ASTOR.IS",
    "BIMAS.IS", "BRSAN.IS", "DOAS.IS", "EKGYO.IS", "ENKAI.IS", "EREGL.IS",
    "FROTO.IS", "GARAN.IS", "GUBRF.IS", "HEKTS.IS", "ISCTR.IS", "KCHOL.IS",
    "KONTR.IS", "KOZAL.IS", "KRDMD.IS", "MGROS.IS", "ODAS.IS", "OYAKC.IS",
    "PETKM.IS", "PGSUS.IS", "SAHOL.IS", "SASA.IS", "SISE.IS", "TCELL.IS",
    "THYAO.IS", "TOASO.IS", "TUPRS.IS", "YKBNK.IS"
]

# Telefondan esnetebileceğiniz değişim aralığı ayarları
col1, col2 = st.columns(2)
with col1:
    min_degisim = st.number_input("Min Değişim (%)", value=0.0, step=0.5)
with col2:
    max_degisim = st.number_input("Max Değişim (%)", value=6.0, step=0.5)

def indikatörleri_ekle(df):
    close = df["Close"]
    
    # RSI (14)
    delta = close.diff()
    gain = (delta.where(delta > 0, 0)).ewm(alpha=1/14, adjust=False).mean()
    loss = (-delta.where(delta < 0, 0)).ewm(alpha=1/14, adjust=False).mean()
    rs = gain / loss
    df["RSI"] = 100 - (100 / (1 + rs))
    
    # Stokastik RSI (14, 14, 3, 3) -> K ve D çizgileri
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

if st.button("Günlük Taramayı Başlat", use_container_width=True):
    sonuclar = []
    ilerleme = st.progress(0)
    
    for i, hisse in enumerate(hisseler):
        try:
            # Günlük (1d) veri çekimi
            df = yf.download(hisse, period="6mo", interval="1d", progress=False)
            if df.empty or len(df) < 40:
                continue
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)

            df = indikatörleri_ekle(df)

            son = df.iloc[-1]
            onceki = df.iloc[-2]

            # 1. Günlük Değişim Yüzdesi Hesabı
            degisim_yuzde = ((son["Close"] - onceki["Close"]) / onceki["Close"]) * 100

            # 2. Stokastik RSI AL Koşulu (K çizgisi D çizgisini yukarı kesti)
            kosul_stoch = (onceki["STOCH_K"] < onceki["STOCH_D"]) and (son["STOCH_K"] > son["STOCH_D"])

            # 3. MACD AL Koşulu (MACD çizgisi Sinyali yukarı kesti)
            kosul_macd = (onceki["MACD"] < onceki["MACD_SIGNAL"]) and (son["MACD"] > son["MACD_SIGNAL"])

            # 4. Değişim %0 ile %6 Arası Koşulu
            kosul_degisim = (degisim_yuzde >= min_degisim) and (degisim_yuzde <= max_degisim)

            # TÜM KOŞULLAR AYNI ANDA SAĞLANIYORSA LİSTEYE EKLE
            if kosul_stoch and kosul_macd and kosul_degisim:
                sonuclar.append({
                    "Hisse": hisse.replace(".IS", ""),
                    "Fiyat": round(son["Close"], 2),
                    "Değişim %": round(degisim_yuzde, 2),
                    "Stok K": round(son["STOCH_K"], 1),
                    "RSI": round(son["RSI"], 1)
                })
        except Exception:
            pass
        ilerleme.progress((i + 1) / len(hisseler))

    if sonuclar:
        st.success(f"{len(sonuclar)} hisse tüm AL kriterlerine uyuyor!")
        st.dataframe(pd.DataFrame(sonuclar), use_container_width=True, hide_index=True)
    else:
        st.warning("Bugün tüm şartları aynı anda sağlayan hisse bulunamadı.")
