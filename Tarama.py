import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="BIST Tüm Tarayıcı", layout="wide")
st.title("📈 BIST Tüm Teknik AL Tarayıcı")

# --- BIST TÜM HİSSE LİSTESİNİ OTOMATİK ÇEKME ---
@st.cache_data(ttl=86400)
def bist_tum_hisseleri_getir():
    try:
        url = "https://githubusercontent.com"
        df_bist = pd.read_json(url)
        semboller = [s.strip() + ".IS" for s in df_bist["symbol"].dropna().unique()]
        if len(semboller) > 100:
            return semboller
    except Exception:
        pass
    # Yedek Geniş Liste (Bağlantı sorunu olursa devreye girer)
    return [
        "AEFES.IS", "AGHOL.IS", "AKBNK.IS", "AKCNS.IS", "AKFGY.IS", "AKFYE.IS", "AKSA.IS", "AKSEN.IS",
        "ALARK.IS", "ALBRK.IS", "ALFAS.IS", "ALTNY.IS", "ANSGR.IS", "ARCLK.IS", "ARDYZ.IS", "ASELS.IS",
        "ASTOR.IS", "ATAKP.IS", "AVPGY.IS", "AYDEM.IS", "BAGFS.IS", "BERA.IS", "BIENY.IS", "BIMAS.IS",
        "BIOEN.IS", "BOBET.IS", "BRISA.IS", "BRSAN.IS", "BRYAT.IS", "BSOKE.IS", "BTCIM.IS", "BUCIM.IS",
        "CANTE.IS", "CCOLA.IS", "CEMTS.IS", "CIMSA.IS", "CLEBI.IS", "CWENE.IS", "DOAS.IS", "DOHOL.IS",
        "ECILC.IS", "ECZYT.IS", "EGEEN.IS", "EKGYO.IS", "ENERY.IS", "ENJSA.IS", "ENKAI.IS", "EREGL.IS",
        "EUPWR.IS", "EUREN.IS", "FROTO.IS", "GARAN.IS", "GESAN.IS", "GIPTA.IS", "GLYHO.IS", "GOLTS.IS",
        "GOZDE.IS", "GUBRF.IS", "GWIND.IS", "HALKB.IS", "HEKTS.IS", "HTTBT.IS", "IPEKE.IS", "ISCTR.IS",
        "ISDMR.IS", "ISGYO.IS", "ISMEN.IS", "IZENR.IS", "IZMDC.IS", "KARSN.IS", "KAYSE.IS", "KCAER.IS",
        "KCHOL.IS", "KLSER.IS", "KMPUR.IS", "KONTR.IS", "KONYA.IS", "KORDS.IS", "KOZAA.IS", "KOZAL.IS",
        "KRDMD.IS", "KTLEV.IS", "LMKDC.IS", "LOGO.IS", "MAVI.IS", "MGROS.IS", "MIATK.IS", "MPARK.IS",
        "NETAS.IS", "NTHOL.IS", "ODAS.IS", "OTKAR.IS", "OYAKC.IS", "PAPIL.IS", "PARSN.IS", "PASEU.IS",
        "PETKM.IS", "PGSUS.IS", "QUAGR.IS", "REEDR.IS", "RGYAS.IS", "RTALB.IS", "SAHOL.IS", "SASA.IS",
        "SAYAS.IS", "SDTTR.IS", "SELEC.IS", "SISE.IS", "SKBNK.IS", "SMRTG.IS", "SNGYO.IS", "SOKM.IS",
        "TABGD.IS", "TAVHL.IS", "TCELL.IS", "THYAO.IS", "TKFEN.IS", "TOASO.IS", "TSKB.IS", "TTKOM.IS",
        "TTRAK.IS", "TUKAS.IS", "TUPRS.IS", "TURSG.IS", "ULKER.IS", "VAKBN.IS", "VESBE.IS", "VESTL.IS",
        "YEOTK.IS", "YKBNK.IS", "YYLGD.IS", "ZOREN.IS"
    ]

hisseler = bist_tum_hisseleri_getir()

# --- SOL YAN SÜTUN (SIDEBAR) GÖSTERGE VE DEĞER AYARLARI ---
st.sidebar.header("⚙️ Gösterge Filtreleri")
st.sidebar.caption(f"Taranacak Havuz: {len(hisseler)} Hisse")

# 1. Değişim Yüzdesi
aktif_degisim = st.sidebar.checkbox("Günlük Değişim (%)", value=True)
if aktif_degisim:
    c1, c2 = st.sidebar.columns(2)
    min_deg = c1.number_input("Min %", value=0.0, step=0.5)
    max_deg = c2.number_input("Max %", value=6.0, step=0.5)

st.sidebar.divider()

# 2. Stokastik RSI
aktif_stoch = st.sidebar.checkbox("Stokastik RSI (K > D Kesişim)", value=True)
if aktif_stoch:
    c1, c2 = st.sidebar.columns(2)
    stoch_len = c1.number_input("RSI Periyot", value=14, min_value=2)
    stoch_ust = c2.number_input("Max K Seviyesi", value=80, min_value=5, max_value=100)

st.sidebar.divider()

# 3. MACD
aktif_macd = st.sidebar.checkbox("MACD (Yukarı Kesişim)", value=True)
if aktif_macd:
    c1, c2, c3 = st.sidebar.columns(3)
    macd_fast = c1.number_input("Hızlı", value=12, min_value=2)
    macd_slow = c2.number_input("Yavaş", value=26, min_value=5)
    macd_sig = c3.number_input("Sinyal", value=9, min_value=2)

st.sidebar.divider()

# 4. RSI
aktif_rsi = st.sidebar.checkbox("RSI Sınır Filtresi", value=False)
if aktif_rsi:
    c1, c2 = st.sidebar.columns(2)
    rsi_periyot = c1.number_input("Periyot", value=14, min_value=2)
    rsi_max = c2.number_input("RSI Altında", value=45, min_value=5, max_value=95)

st.sidebar.divider()

# 5. EMA
aktif_ema = st.sidebar.checkbox("EMA (Fiyat > EMA)", value=False)
if aktif_ema:
    ema_periyot = st.sidebar.number_input("EMA Uzunluğu", value=50, min_value=5)

st.sidebar.divider()

# 6. SMA
aktif_sma = st.sidebar.checkbox("SMA (Fiyat > SMA)", value=False)
if aktif_sma:
    sma_periyot = st.sidebar.number_input("SMA Uzunluğu", value=20, min_value=5)


# --- ANA EKRAN ZAMAN BUTONLARI ---
zaman_secimi = st.radio(
    "Zaman Aralığı:",
    options=["15 Dakika", "1 Saat", "4 Saat", "Günlük", "Haftalık"],
    index=3,
    horizontal=True
)

zaman_ayarlari = {
    "15 Dakika": {"interval": "15m", "period": "1mo"},
    "1 Saat":    {"interval": "1h",  "period": "3mo"},
    "4 Saat":    {"interval": "1h",  "period": "6mo"},
    "Günlük":    {"interval": "1d",  "period": "1y"},
    "Haftalık":  {"interval": "1wk", "period": "2y"}
}

def analiz_et(df):
    close = df["Close"]
    
    # RSI
    r_len = rsi_periyot if aktif_rsi else 14
    delta = close.diff()
    gain = (delta.where(delta > 0, 0)).ewm(alpha=1/r_len, adjust=False).mean()
    loss = (-delta.where(delta < 0, 0)).ewm(alpha=1/r_len, adjust=False).mean()
    df["RSI"] = 100 - (100 / (1 + (gain / loss)))
    
    # Stokastik RSI
    s_len = stoch_len if aktif_stoch else 14
    min_rsi = df["RSI"].rolling(window=s_len).min()
    max_rsi = df["RSI"].rolling(window=s_len).max()
    stoch_raw = ((df["RSI"] - min_rsi) / (max_rsi - min_rsi)) * 100
    df["STOCH_K"] = stoch_raw.rolling(window=3).mean()
    df["STOCH_D"] = df["STOCH_K"].rolling(window=3).mean()
    
    # MACD
    f_len = macd_fast if aktif_macd else 12
    sl_len = macd_slow if aktif_macd else 26
    sg_len = macd_sig if aktif_macd else 9
    ema_f = close.ewm(span=f_len, adjust=False).mean()
    ema_sl = close.ewm(span=sl_len, adjust=False).mean()
    df["MACD"] = ema_f - ema_sl
    df["MACD_SIGNAL"] = df["MACD"].ewm(span=sg_len, adjust=False).mean()
    
    # EMA ve SMA
    if aktif_ema:
        df["EMA"] = close.ewm(span=ema_periyot, adjust=False).mean()
    if aktif_sma:
        df["SMA"] = close.rolling(window=sma_periyot).mean()
        
    return df

if st.button(f"🚀 BIST Tüm ({len(hisseler)} Hisse) - {zaman_secimi} Tara", use_container_width=True):
    sonuclar = []
    ilerleme = st.progress(0)
    durum_metni = st.empty()
    ayar = zaman_ayarlari[zaman_secimi]
    
    # Hızlı tarama için hisseleri 60'arlı paketler halinde indir
    paket_boyutu = 60
    toplam_paket = (len(hisseler) + paket_boyutu - 1) // paket_boyutu
    
    for p in range(toplam_paket):
        grup = hisseler[p * paket_boyutu : (p + 1) * paket_boyutu]
        durum_metni.text(f"Taranıyor: {min((p+1)*paket_boyutu, len(hisseler))} / {len(hisseler)} hisse...")
        
        try:
            # Günlük değişim verisini toplu çek
            df_gun_toplu = yf.download(grup, period="5d", interval="1d", group_by="ticker", progress=False)
            # Seçilen periyot verisini toplu çek
            df_per_toplu = yf.download(grup, period=ayar["period"], interval=ayar["interval"], group_by="ticker", progress=False)
            
            for hisse in grup:
                try:
                    df_g = df_gun_toplu[hisse].dropna() if len(grup) > 1 else df_gun_toplu.dropna()
                    if len(df_g) < 2:
                        continue
                    gunluk_deg = ((df_g["Close"].iloc[-1] - df_g["Close"].iloc[-2]) / df_g["Close"].iloc[-2]) * 100
                    
                    # 1. Değişim Filtresi
                    if aktif_degisim and not (min_deg <= gunluk_deg <= max_deg):
                        continue
                        
                    df = df_per_toplu[hisse].dropna() if len(grup) > 1 else df_per_toplu.dropna()
                    if zaman_secimi == "4 Saat":
                        df = df.resample("4h").agg({"Open":"first", "High":"max", "Low":"min", "Close":"last", "Volume":"sum"}).dropna()
                        
                    if len(df) < 35:
                        continue
                        
                    df = analiz_et(df)
                    son = df.iloc[-1]
                    onceki = df.iloc[-2]
                    
                    # Seçili göstergelerin kontrolü
                    if aktif_stoch:
                        if not ((onceki["STOCH_K"] < onceki["STOCH_D"]) and (son["STOCH_K"] > son["STOCH_D"]) and (son["STOCH_K"] <= stoch_ust)):
                            continue
                    if aktif_macd:
                        if not ((onceki["MACD"] < onceki["MACD_SIGNAL"]) and (son["MACD"] > son["MACD_SIGNAL"])):
                            continue
                    if aktif_rsi:
                        if not (son["RSI"] <= rsi_max):
                            continue
                    if aktif_ema:
                        if not (son["Close"] > son["EMA"]):
                            continue
                    if aktif_sma:
                        if not (son["Close"] > son["SMA"]):
                            continue
                            
                    sonuclar.append({
                        "Hisse": hisse.replace(".IS", ""),
                        "Fiyat": round(son["Close"], 2),
                        "Günlük %": round(gunluk_deg, 2),
                        "Stok K": round(son["STOCH_K"], 1),
                        "RSI": round(son["RSI"], 1)
                    })
                except Exception:
                    continue
        except Exception:
            pass
            
        ilerleme.progress((p + 1) / toplam_paket)
        
    durum_metni.empty()
    if sonuclar:
        st.success(f"[{zaman_secimi}] periyodunda {len(sonuclar)} hisse bulundu!")
        st.dataframe(pd.DataFrame(sonuclar), use_container_width=True, hide_index=True)
    else:
        st.warning("Seçili kriterlerin tamamına uyan hisse bulunamadı.")
