import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="BIST Tüm Tarayıcı", layout="wide")
st.title("📈 BIST Tüm Teknik AL Tarayıcı")

BIST_KODLARI = [
    "A1CAP", "ACSEL", "ADEL", "ADESE", "ADGYO", "AEFES", "AFYON", "AGESA", "AGHOL", "AGROT",
    "AGYO", "AHGAZ", "AKBNK", "AKCNS", "AKENR", "AKFGY", "AKFYE", "AKGRT", "AKMGY", "AKSA",
    "AKSEN", "AKSGY", "AKSUE", "AKYHO", "ALARK", "ALBRK", "ALCAR", "ALCTL", "ALFAS", "ALGYO",
    "ALKA", "ALKIM", "ALMAD", "ALTNY", "ALVES", "ANELE", "ANGEN", "ANHYT", "ANSGR", "ARASE",
    "ARCLK", "ARDYZ", "ARENA", "ARSAN", "ARTMS", "ARZUM", "ASELS", "ASGYO", "ASTOR", "ASUZU",
    "ATAGY", "ATAKP", "ATATP", "ATEKS", "ATLAS", "ATSYH", "AVGYO", "AVHOL", "AVOD", "AVPGY",
    "AVTUR", "AYCES", "AYDEM", "AYEN", "AYES", "AYGAZ", "AZTEK", "BAGFS", "BAHKM", "BAKAB",
    "BALAT", "BANVT", "BARMA", "BASCM", "BASGZ", "BAYRK", "BEGYO", "BERA", "BEYAZ", "BFREN",
    "BIENY", "BIGCH", "BIMAS", "BINHO", "BIOEN", "BIZIM", "BJKAS", "BLCYT", "BMSCH", "BMSTL",
    "BNTAS", "BOBET", "BORLS", "BORSK", "BOSSA", "BRISA", "BRKO", "BRKSN", "BRKVY", "BRLSM",
    "BRMEN", "BRSAN", "BRYAT", "BSOKE", "BTCIM", "BUCIM", "BURCE", "BURVA", "BVSAN", "BYDNR",
    "CANTE", "CASA", "CATES", "CCOLA", "CELHA", "CEMAS", "CEMTS", "CEOEM", "CIMSA", "CLEBI",
    "CMBTN", "CMENT", "CONSE", "COSMO", "CRDFA", "CRFSA", "CUSAN", "CVKMD", "CWENE", "DAGHL",
    "DAGI", "DAPGM", "DARDL", "DCTTR", "DENGE", "DERHL", "DERIM", "DESA", "DESPC", "DEVA",
    "DGATE", "DGGYO", "DGNMO", "DIRIT", "DITAS", "DMRGD", "DMSAS", "DNISI", "DOAS", "DOBUR",
    "DOCO", "DOFER", "DOGUB", "DOHOL", "DOKTA", "DURDO", "DYOBY", "DZGYO", "EBEBK", "ECILC",
    "ECZYT", "EDATA", "EDIP", "EFORC", "EGEEN", "EGEPO", "EGGUB", "EGPRO", "EGSER", "EKGYO",
    "EKIZ", "EKOS", "EKSUN", "ELITE", "EMKEL", "EMNIS", "ENERY", "ENJSA", "ENKAI", "ENSRI",
    "ENTRA", "EPLAS", "ERBOS", "ERCB", "EREGL", "ERSU", "ESCAR", "ESCOM", "ESEN", "ETILR",
    "ETYAT", "EUHOL", "EUKYO", "EUPWR", "EUREN", "EUYO", "EYGYO", "FADE", "FENER", "FLAP",
    "FMIZP", "FONET", "FORMT", "FORTE", "FRIGO", "FROTO", "FZLGY", "GARAN", "GARFA", "GEDIK",
    "GEDZA", "GENIL", "GENTS", "GEREL", "GESAN", "GIPTA", "GLBMD", "GLCVY", "GLRYH", "GLYHO",
    "GMTAS", "GOKNR", "GOLTS", "GOODY", "GOZDE", "GRNYO", "GRSEL", "GRTRK", "GSDDE", "GSDHO",
    "GSRAY", "GUBRF", "GWIND", "GZNMI", "HALKB", "HATEK", "HATSN", "HDFGS", "HEDEF", "HEKTS",
    "HKTM", "HLGYO", "HOROZ", "HRKET", "HTTBT", "HUBVC", "HUNER", "HURGZ", "ICBCT", "ICUGS",
    "IDGYO", "IEYHO", "IHAAS", "IHEVA", "IHGZT", "IHLAS", "IHLGM", "IHYAY", "IMASM", "INDES",
    "INFO", "INGRM", "INTEM", "INVEO", "INVES", "IPEKE", "ISATR", "ISBIR", "ISBTR", "ISCTR",
    "ISDMR", "ISFIN", "ISGSY", "ISGYO", "ISKPL", "ISKUR", "ISMEN", "ISSEN", "ISYAT", "IZENR",
    "IZFAS", "IZINV", "IZMDC", "JANTS", "KAPLM", "KAREL", "KARSN", "KARTN", "KARYE", "KATMR",
    "KAYSE", "KBORU", "KCAER", "KCHOL", "KENT", "KERVN", "KERVT", "KFEIN", "KGYO", "KIMMR",
    "KLGYO", "KLKIM", "KLMSN", "KLNMA", "KLRHO", "KLSER", "KLSYN", "KMPUR", "KNFRT", "KOCMT",
    "KONKA", "KONTR", "KONYA", "KOPOL", "KORDS", "KOTON", "KOZAA", "KOZAL", "KRDMA", "KRDMB",
    "KRDMD", "KRGYO", "KRONT", "KRPLS", "KRSTL", "KRTEK", "KRVGD", "KSTUR", "KTLEV", "KTSKR",
    "KUTPO", "KUVVA", "KUYAS", "KZBGY", "KZGYO", "LIDER", "LIDFA", "LILAK", "LINK", "LKMNH",
    "LMKDC", "LOGO", "LRSHO", "LUKSK", "MAALT", "MACKO", "MAGEN", "MAKIM", "MAKTK", "MANAS",
    "MARBL", "MARKA", "MARTI", "MAVI", "MEDTR", "MEGAP", "MEGMT", "MEKAG", "MEPET", "MERCN",
    "MERIT", "MERKO", "METRO", "METUR", "MGROS", "MHRGY", "MIATK", "MIPAZ", "MMCAS", "MNDRS",
    "MNDTR", "MOBTL", "MOGAN", "MPARK", "MRGYO", "MRSHL", "MSGYO", "MTRKS", "MTRYO", "MZHLD",
    "NATEN", "NETAS", "NIBAS", "NTGAZ", "NTHOL", "NUGYO", "NUHCM", "OBAMS", "OBASE", "ODAS",
    "ODINE", "OFSYM", "ONCSM", "ONRYT", "ORCAY", "ORGE", "ORMA", "OSMEN", "OSTIM", "OTKAR",
    "OTTO", "OYAKC", "OYAYO", "OYLUM", "OYYAT", "OZGYO", "OZKGY", "OZRDN", "OZSUB", "OZYSR",
    "PAGYO", "PAMEL", "PAPIL", "PARSN", "PASEU", "PATEK", "PCILT", "PEHOL", "PEKGY", "PENGD",
    "PENTA", "PETKM", "PETUN", "PGSUS", "PINSU", "PKART", "PKENT", "PLTUR", "PNLSN", "PNSUT",
    "POLHO", "POLTK", "PRDGS", "PRKAB", "PRKME", "PRZMA", "PSDTC", "PSGYO", "QNBFB", "QNBFL",
    "QUAGR", "RALYH", "RAYSG", "REEDR", "RGYAS", "RNPOL", "RODRG", "ROYAL", "RTALB", "RUBNS",
    "RYGYO", "RYSAS", "SAFKR", "SAHOL", "SAMAT", "SANEL", "SANFM", "SANKO", "SARKY", "SASA",
    "SAYAS", "SDTTR", "SEGYO", "SEKFK", "SEKUR", "SELEC", "SELGD", "SELVA", "SEYKM", "SILVR",
    "SISE", "SKBNK", "SKTAS", "SKYLP", "SKYMD", "SMART", "SMRTG", "SNGYO", "SNICA", "SNKRN",
    "SNPAM", "SODSN", "SOKE", "SOKM", "SONME", "SRVGY", "SUMAS", "SUNTK", "SURGY", "SUWEN",
    "TABGD", "TARKM", "TATEN", "TATGD", "TAVHL", "TBORG", "TCELL", "TDGYO", "TEKTU", "TERA",
    "TETMT", "TEZOL", "TGSAS", "THYAO", "TKFEN", "TKNSA", "TLMAN", "TMPOL", "TMSN", "TNZTP",
    "TOASO", "TRCAS", "TRGYO", "TRILC", "TSGYO", "TSKB", "TSPOR", "TTKOM", "TTRAK", "TUCLK",
    "TUKAS", "TUPRS", "TUREX", "TURGG", "TURSG", "UFUK", "ULAS", "ULKER", "ULUFA", "ULUSE",
    "ULUUN", "UMPAS", "UNLU", "USAK", "UZERB", "VAKBN", "VAKFN", "VAKKO", "VANGD", "VBTYZ",
    "VERTU", "VERUS", "VESBE", "VESTL", "VKFYO", "VKGYO", "VKING", "VRGYO", "YAPRK", "YATAS",
    "YAYLA", "YBTAS", "YEOTK", "YESIL", "YGGYO", "YGYO", "YKBNK", "YKSLN", "YONGA", "YUNSA",
    "YYAPI", "YYLGD", "ZEDUR", "ZOREN", "ZRGYO"
]

hisseler = [kod + ".IS" for kod in BIST_KODLARI]

st.sidebar.header("⚙️ Gösterge Filtreleri")
st.sidebar.success(f"Aktif Havuz: {len(hisseler)} BIST Hissesi")

aktif_degisim = st.sidebar.checkbox("Günlük Değişim (%)", value=True)
if aktif_degisim:
    c1, c2 = st.sidebar.columns(2)
    min_deg = c1.number_input("Min %", value=0.0, step=0.5)
    max_deg = c2.number_input("Max %", value=6.0, step=0.5)

st.sidebar.divider()

aktif_stoch = st.sidebar.checkbox("Stokastik RSI (K > D Kesişim)", value=True)
if aktif_stoch:
    c1, c2 = st.sidebar.columns(2)
    stoch_len = c1.number_input("RSI Periyot", value=14, min_value=2)
    stoch_ust = c2.number_input("Max K Seviyesi", value=80, min_value=5, max_value=100)

st.sidebar.divider()

aktif_macd = st.sidebar.checkbox("MACD (Yukarı Kesişim)", value=True)
if aktif_macd:
    c1, c2, c3 = st.sidebar.columns(3)
    macd_fast = c1.number_input("Hızlı", value=12, min_value=2)
    macd_slow = c2.number_input("Yavaş", value=26, min_value=5)
    macd_sig = c3.number_input("Sinyal", value=9, min_value=2)

st.sidebar.divider()

aktif_ema_kesisim = st.sidebar.checkbox("EMA Kesişimi (Kısa > Uzun)", value=False)
if aktif_ema_kesisim:
    c1, c2 = st.sidebar.columns(2)
    ema_kisa = c1.number_input("Kısa EMA", value=9, min_value=2)
    ema_uzun = c2.number_input("Uzun EMA", value=21, min_value=5)

st.sidebar.divider()

aktif_sma_kesisim = st.sidebar.checkbox("SMA Kesişimi (Kısa > Uzun)", value=False)
if aktif_sma_kesisim:
    c1, c2 = st.sidebar.columns(2)
    sma_kisa = c1.number_input("Kısa SMA", value=20, min_value=2)
    sma_uzun = c2.number_input("Uzun SMA", value=50, min_value=5)

st.sidebar.divider()

aktif_rsi = st.sidebar.checkbox("RSI Sınır Filtresi", value=False)
if aktif_rsi:
    c1, c2 = st.sidebar.columns(2)
    rsi_periyot = c1.number_input("Periyot", value=14, min_value=2)
    rsi_max = c2.number_input("RSI Altında", value=45, min_value=5, max_value=95)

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
    r_len = rsi_periyot if aktif_rsi else 14
    delta = close.diff()
    gain = (delta.where(delta > 0, 0)).ewm(alpha=1/r_len, adjust=False).mean()
    loss = (-delta.where(delta < 0, 0)).ewm(alpha=1/r_len, adjust=False).mean()
    df["RSI"] = 100 - (100 / (1 + (gain / loss)))
    
    s_len = stoch_len if aktif_stoch else 14
    min_rsi = df["RSI"].rolling(window=s_len).min()
    max_rsi = df["RSI"].rolling(window=s_len).max()
    stoch_raw = ((df["RSI"] - min_rsi) / (max_rsi - min_rsi)) * 100
    df["STOCH_K"] = stoch_raw.rolling(window=3).mean()
    df["STOCH_D"] = df["STOCH_K"].rolling(window=3).mean()
    
    f_len = macd_fast if aktif_macd else 12
    sl_len = macd_slow if aktif_macd else 26
    sg_len = macd_sig if aktif_macd else 9
    ema_f = close.ewm(span=f_len, adjust=False).mean()
    ema_sl = close.ewm(span=sl_len, adjust=False).mean()
    df["MACD"] = ema_f - ema_sl
    df["MACD_SIGNAL"] = df["MACD"].ewm(span=sg_len, adjust=False).mean()
    
    if aktif_ema_kesisim:
        df["EMA_KISA"] = close.ewm(span=ema_kisa, adjust=False).mean()
        df["EMA_UZUN"] = close.ewm(span=ema_uzun, adjust=False).mean()
    if aktif_sma_kesisim:
        df["SMA_KISA"] = close.rolling(window=sma_kisa).mean()
        df["SMA_UZUN"] = close.rolling(window=sma_uzun).mean()
    return df

if st.button(f"🚀 BIST Tüm ({len(hisseler)} Hisse) - {zaman_secimi} Tara", use_container_width=True):
    sonuclar = []
    ilerleme = st.progress(0)
    durum_metni = st.empty()
    ayar = zaman_ayarlari[zaman_secimi]
    
    paket_boyutu = 75
    toplam_paket = (len(hisseler) + paket_boyutu - 1) // paket_boyutu
    
    for p in range(toplam_paket):
        grup = hisseler[p * paket_boyutu : (p + 1) * paket_boyutu]
        durum_metni.text(f"Taranıyor: {min((p+1)*paket_boyutu, len(hisseler))} / {len(hisseler)} hisse...")
        try:
            df_gun_toplu = yf.download(grup, period="5d", interval="1d", group_by="ticker", progress=False)
            df_per_toplu = yf.download(grup, period=ayar["period"], interval=ayar["interval"], group_by="ticker", progress=False)
            
            for hisse in grup:
                try:
                    df_g = df_gun_toplu[hisse].dropna() if len(grup) > 1 else df_gun_toplu.dropna()
                    if len(df_g) < 2:
                        continue
                    gunluk_deg = ((df_g["Close"].iloc[-1] - df_g["Close"].iloc[-2]) / df_g["Close"].iloc[-2]) * 100
                    
                    if aktif_degisim and not (min_deg <= gunluk_deg <= max_deg):
                        continue
                        
                    df = df_per_toplu[hisse].dropna() if len(grup) > 1 else df_per_toplu.dropna()
                    if zaman_secimi == "4 Saat":
                        df = df.resample("4h").agg({"Open":"first", "High":"max", "Low":"min", "Close":"last", "Volume":"sum"}).dropna()
                        
                    min_veri = 35
                    if aktif_ema_kesisim:
                        min_veri = max(min_veri, ema_uzun + 2)
                    if aktif_sma_kesisim:
                        min_veri = max(min_veri, sma_uzun + 2)
                    if len(df) < min_veri:
                        continue
                        
                    df = analiz_et(df)
                    son = df.iloc[-1]
                    onceki = df.iloc[-2]
                    
                    if aktif_stoch:
                        if not ((onceki["STOCH_K"] < onceki["STOCH_D"]) and (son["STOCH_K"] > son["STOCH_D"]) and (son["STOCH_K"] <= stoch_ust)):
                            continue
                    if aktif_macd:
                        if not ((onceki["MACD"] < onceki["MACD_SIGNAL"]) and (son["MACD"] > son["MACD_SIGNAL"])):
                            continue
                    if aktif_ema_kesisim:
                        if not ((onceki["EMA_KISA"] < onceki["EMA_UZUN"]) and (son["EMA_KISA"] > son["EMA_UZUN"])):
                            continue
                    if aktif_sma_kesisim:
                        if not ((onceki["SMA_KISA"] < onceki["SMA_UZUN"]) and (son["SMA_KISA"] > son["SMA_UZUN"])):
                            continue
                    if aktif_rsi:
                        if not (son["RSI"] <= rsi_max):
                            continue
                            
                    hacim_lot = int(son["Volume"]) if pd.notna(son["Volume"]) else 0
                    sonuclar.append({
                        "Hisse": hisse.replace(".IS", ""),
                        "Fiyat": round(son["Close"], 2),
                        "Günlük %": round(gunluk_deg, 2),
                        "Hacim (Lot)": f"{hacim_lot:,}".replace(",", "."),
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
