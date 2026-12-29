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

# --- MOBİL YAN YANA KUTU VE ÜST ÜSTE (+/-) CSS AYARI ---
st.markdown("""
<style>
    /* Yan menüdeki sütunların mobilde alt alta kaymasını engelle */
    [data-testid="stSidebar"] [data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        gap: 4px !important;
    /* Kutucukların arasındaki boşluğu buradan ayarlayın (örn: 2px veya 4px) */
    [data-testid="stSidebar"] [data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        justify-content: flex-start !important;
        gap: 3px !important;  /* <-- İKİ KUTU ARASI BOŞLUK (0px yaparsanız yapışır) */
    }

    /* Sütunların sağa doğru açılmasını engelleyen kilit kural */
    [data-testid="stSidebar"] [data-testid="stColumn"],
    [data-testid="stSidebar"] [data-testid="column"] {
        flex: 0 0 auto !important;
        width: fit-content !important;
        min-width: 0 !important;
        padding: 0 !important;
    }

    /* Sayı kutusunun + ve - butonlarını üst üste diz ve küçült */
    [data-testid="stNumberInput"] > div {
        position: relative !important;
    }
    [data-testid="stNumberInput"] input {
        padding: 4px 22px 4px 6px !important;
        font-size: 13px !important;
        height: 34px !important;
    }
    [data-testid="stNumberInput"] button {
        position: absolute !important;
        right: 2px !important;
        width: 18px !important;
        height: 15px !important;
        padding: 0 !important;
        min-height: 0 !important;
        line-height: 1 !important;
    }
    [data-testid="stNumberInput"] button:first-of-type {
        bottom: 2px !important;
    }
    [data-testid="stNumberInput"] button:last-of-type {
        top: 2px !important;
    }
    /* Selectbox (Zaman kutusu) sıkılaştırma */
    [data-testid="stSidebar"] [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        padding: 2px 4px !important;
        font-size: 12px !important;
        min-height: 34px !important;
    }
    [data-testid="stSidebar"] label {
        font-size: 11px !important;
        margin-bottom: 1px !important;
    }
</style>
""", unsafe_allow_html=True)

# --- MİNİMALİST DAR KUTUCUK VE ÜST ÜSTE (+/-) CSS AYARI ---
st.markdown("""
<style>
    /* Kutucuk gruplarını sola yasla ve yayılmalarını engelle */
    [data-testid="stSidebar"] [data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        justify-content: flex-start !important;
        gap: 6px !important;
    }
    /* Sütunların ekranı kaplamasını durdur, sadece içeriği kadar yer kaplasın */
    [data-testid="stSidebar"] [data-testid="column"] {
        flex: 0 0 auto !important;
        width: auto !important;
        min-width: 0 !important;
    }
    /* Sayı kutusunu sadece sayı + oklar sığacak kadar daralt (56px) */
    [data-testid="stSidebar"] [data-testid="stNumberInput"] {
        width: 56px !important;
        max-width: 56px !important;
    }
    [data-testid="stNumberInput"] > div {
        position: relative !important;
        width: 56px !important;
    }
    [data-testid="stNumberInput"] input {
        width: 56px !important;
        padding: 2px 18px 2px 5px !important;
        font-size: 12px !important;
        height: 30px !important;
        text-align: left !important;
    }
    /* + ve - butonlarını sayının hemen sağında üst üste sıkıştır */
    [data-testid="stNumberInput"] button {
        position: absolute !important;
        right: 1px !important;
        width: 16px !important;
        height: 13px !important;
        padding: 0 !important;
        min-height: 0 !important;
        line-height: 1 !important;
        border: none !important;
    }
    [data-testid="stNumberInput"] button:first-of-type {
        bottom: 1px !important;
    }
    [data-testid="stNumberInput"] button:last-of-type {
        top: 1px !important;
    }
    /* Zaman seçici kutusunu daralt (68px) */
    [data-testid="stSidebar"] [data-testid="stSelectbox"] {
        width: 68px !important;
        max-width: 68px !important;
    }
    [data-testid="stSidebar"] [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        padding: 1px 4px !important;
        font-size: 11px !important;
        min-height: 30px !important;
    }
    /* Üst etiketleri küçült */
    [data-testid="stSidebar"] label {
        font-size: 10px !important;
        margin-bottom: 1px !important;
        white-space: nowrap !important;
    }
</style>
""", unsafe_allow_html=True)

st.sidebar.header("⚙️ Gösterge & Zaman")
st.sidebar.caption(f"Havuz: {len(hisseler)} BIST Hissesi")

ZAMANLAR = ["15dk", "30dk", "1s", "2s", "4s", "Günlük"]
aktif_kurallar = []

# 1. Günlük Değişim
aktif_degisim = st.sidebar.checkbox("Günlük Değişim (%)", value=True)
if aktif_degisim:
    c1, c2 = st.sidebar.columns(2)
    min_deg = c1.number_input("Min %", value=0.0, step=0.5)
    max_deg = c2.number_input("Max %", value=6.0, step=0.5)
    aktif_kurallar.append(f"Günlük Değişim %{min_deg} - %{max_deg}")

# 2. Stokastik RSI
aktif_stoch = st.sidebar.checkbox("Stokastik RSI Yukarı Keser", value=True)
if aktif_stoch:
    c1, c2, c3 = st.sidebar.columns(3)
    stoch_zaman = c1.selectbox("Zaman", ZAMANLAR, index=5, key="st_z")
    stoch_len = c2.number_input("Periyot", value=14, min_value=2, key="st_p")
    stoch_ust = c3.number_input("Max K", value=80, min_value=5, max_value=100, key="st_u")
    aktif_kurallar.append(f"Stokastik RSI Yukarı Keser (K<{stoch_ust}) — **{stoch_zaman}**")

# 3. MACD
aktif_macd = st.sidebar.checkbox("MACD Yukarı Keser", value=True)
if aktif_macd:
    c1, c2, c3, c4 = st.sidebar.columns(4)
    macd_zaman = c1.selectbox("Zaman", ZAMANLAR, index=5, key="mc_z")
    macd_fast = c2.number_input("Hızlı", value=12, min_value=2, key="mc_f")
    macd_slow = c3.number_input("Yavaş", value=26, min_value=5, key="mc_s")
    macd_sig = c4.number_input("Sinyal", value=9, min_value=2, key="mc_sg")
    aktif_kurallar.append(f"MACD ({macd_fast},{macd_slow},{macd_sig}) Yukarı Keser — **{macd_zaman}**")

# 4. EMA Kesişimi
aktif_ema = st.sidebar.checkbox("EMA Yukarı Keser EMA", value=False)
if aktif_ema:
    c1, c2, c3 = st.sidebar.columns(3)
    ema_zaman = c1.selectbox("Zaman", ZAMANLAR, index=5, key="em_z")
    ema_kisa = c2.number_input("Kısa", value=9, min_value=2, key="em_k")
    ema_uzun = c3.number_input("Uzun", value=21, min_value=5, key="em_u")
    aktif_kurallar.append(f"EMA({ema_kisa}) Yukarı Keser EMA({ema_uzun}) — **{ema_zaman}**")

# 5. SMA Kesişimi
aktif_sma = st.sidebar.checkbox("SMA Yukarı Keser SMA", value=False)
if aktif_sma:
    c1, c2, c3 = st.sidebar.columns(3)
    sma_zaman = c1.selectbox("Zaman", ZAMANLAR, index=0, key="sm_z")
    sma_kisa = c2.number_input("Kısa", value=20, min_value=2, key="sm_k")
    sma_uzun = c3.number_input("Uzun", value=50, min_value=5, key="sm_u")
    aktif_kurallar.append(f"SMA({sma_kisa}) Yukarı Keser SMA({sma_uzun}) — **{sma_zaman}**")

# 6. RSI Sınır
aktif_rsi = st.sidebar.checkbox("RSI Sınır Altında", value=False)
if aktif_rsi:
    c1, c2, c3 = st.sidebar.columns(3)
    rsi_zaman = c1.selectbox("Zaman", ZAMANLAR, index=5, key="rs_z")
    rsi_periyot = c2.number_input("Periyot", value=14, min_value=2, key="rs_p")
    rsi_max = c3.number_input("Max", value=45, min_value=5, max_value=95, key="rs_m")
    aktif_kurallar.append(f"RSI({rsi_periyot}) < {rsi_max} — **{rsi_zaman}**")


st.subheader("📋 Seçili Tarama Kuralları")
if aktif_kurallar:
    for kural in aktif_kurallar:
        st.markdown(f"✅ {kural}")
else:
    st.warning("Sol menüden en az bir gösterge seçin.")

def mum_olustur(df_ham, hedef_zaman):
    if df_ham is None or df_ham.empty:
        return pd.DataFrame()
    if hedef_zaman in ["15dk", "1s", "Günlük"]:
        return df_ham
    kural_map = {"30dk": "30min", "2s": "2h", "4s": "4h"}
    return df_ham.resample(kural_map[hedef_zaman]).agg({
        "Open": "first", "High": "max", "Low": "min", "Close": "last", "Volume": "sum"
    }).dropna()

def indikatör_hesapla(df, tip):
    close = df["Close"]
    if tip == "STOCH":
        delta = close.diff()
        gain = (delta.where(delta > 0, 0)).ewm(alpha=1/stoch_len, adjust=False).mean()
        loss = (-delta.where(delta < 0, 0)).ewm(alpha=1/stoch_len, adjust=False).mean()
        rsi = 100 - (100 / (1 + (gain / loss)))
        min_r = rsi.rolling(window=stoch_len).min()
        max_r = rsi.rolling(window=stoch_len).max()
        k = (((rsi - min_r) / (max_r - min_r)) * 100).rolling(window=3).mean()
        d = k.rolling(window=3).mean()
        return k, d
    elif tip == "MACD":
        ema_f = close.ewm(span=macd_fast, adjust=False).mean()
        ema_s = close.ewm(span=macd_slow, adjust=False).mean()
        m = ema_f - ema_s
        s = m.ewm(span=macd_sig, adjust=False).mean()
        return m, s
    elif tip == "EMA":
        return close.ewm(span=ema_kisa, adjust=False).mean(), close.ewm(span=ema_uzun, adjust=False).mean()
    elif tip == "SMA":
        return close.rolling(window=sma_kisa).mean(), close.rolling(window=sma_uzun).mean()
    elif tip == "RSI":
        delta = close.diff()
        gain = (delta.where(delta > 0, 0)).ewm(alpha=1/rsi_periyot, adjust=False).mean()
        loss = (-delta.where(delta < 0, 0)).ewm(alpha=1/rsi_periyot, adjust=False).mean()
        return 100 - (100 / (1 + (gain / loss)))

if st.button("🚀 Taramayı Başlat", use_container_width=True, disabled=len(aktif_kurallar) == 0):
    sonuclar = []
    ilerleme = st.progress(0)
    durum = st.empty()

    # Sadece seçili göstergelerin ihtiyaç duyduğu ham veri tiplerini belirle (Hız optimizasyonu)
    gereken_ham = {"Günlük"}
    secili_zamanlar = []
    if aktif_stoch: secili_zamanlar.append(stoch_zaman)
    if aktif_macd:  secili_zamanlar.append(macd_zaman)
    if aktif_ema:   secili_zamanlar.append(ema_zaman)
    if aktif_sma:   secili_zamanlar.append(sma_zaman)
    if aktif_rsi:   secili_zamanlar.append(rsi_zaman)

    for z in secili_zamanlar:
        if z in ["15dk", "30dk"]: gereken_ham.add("15m")
        elif z in ["1s", "2s", "4s"]: gereken_ham.add("1h")

    paket_boyutu = 75
    toplam_paket = (len(hisseler) + paket_boyutu - 1) // paket_boyutu

    for p in range(toplam_paket):
        grup = hisseler[p * paket_boyutu : (p + 1) * paket_boyutu]
        durum.text(f"Taranıyor: {min((p+1)*paket_boyutu, len(hisseler))} / {len(hisseler)} hisse...")
        try:
            veriler = {}
            veriler["Günlük"] = yf.download(grup, period="1y", interval="1d", group_by="ticker", progress=False)
            if "15m" in gereken_ham:
                veriler["15m"] = yf.download(grup, period="1mo", interval="15m", group_by="ticker", progress=False)
            if "1h" in gereken_ham:
                veriler["1h"] = yf.download(grup, period="6mo", interval="1h", group_by="ticker", progress=False)

            for hisse in grup:
                try:
                    df_g = veriler["Günlük"][hisse].dropna()
                    if len(df_g) < 2: continue
                    gunluk_deg = ((df_g["Close"].iloc[-1] - df_g["Close"].iloc[-2]) / df_g["Close"].iloc[-2]) * 100

                    if aktif_degisim and not (min_deg <= gunluk_deg <= max_deg):
                        continue

                    def veri_al(z_adi):
                        ham_key = "15m" if z_adi in ["15dk", "30dk"] else ("1h" if z_adi in ["1s", "2s", "4s"] else "Günlük")
                        return mum_olustur(veriler[ham_key][hisse].dropna(), z_adi)

                    if aktif_stoch:
                        df_s = veri_al(stoch_zaman)
                        if len(df_s) < stoch_len + 5: continue
                        k, d = indikatör_hesapla(df_s, "STOCH")
                        if not ((k.iloc[-2] < d.iloc[-2]) and (k.iloc[-1] > d.iloc[-1]) and (k.iloc[-1] <= stoch_ust)):
                            continue

                    if aktif_macd:
                        df_m = veri_al(macd_zaman)
                        if len(df_m) < macd_slow + 5: continue
                        m, s = indikatör_hesapla(df_m, "MACD")
                        if not ((m.iloc[-2] < s.iloc[-2]) and (m.iloc[-1] > s.iloc[-1])):
                            continue

                    if aktif_ema:
                        df_e = veri_al(ema_zaman)
                        if len(df_e) < ema_uzun + 2: continue
                        ek, eu = indikatör_hesapla(df_e, "EMA")
                        if not ((ek.iloc[-2] < eu.iloc[-2]) and (ek.iloc[-1] > eu.iloc[-1])):
                            continue

                    if aktif_sma:
                        df_sm = veri_al(sma_zaman)
                        if len(df_sm) < sma_uzun + 2: continue
                        sk, su = indikatör_hesapla(df_sm, "SMA")
                        if not ((sk.iloc[-2] < su.iloc[-2]) and (sk.iloc[-1] > su.iloc[-1])):
                            continue

                    if aktif_rsi:
                        df_r = veri_al(rsi_zaman)
                        if len(df_r) < rsi_periyot + 2: continue
                        r = indikatör_hesapla(df_r, "RSI")
                        if not (r.iloc[-1] <= rsi_max):
                            continue

                    hacim_lot = int(df_g["Volume"].iloc[-1]) if pd.notna(df_g["Volume"].iloc[-1]) else 0
                    sonuclar.append({
                        "Hisse": hisse.replace(".IS", ""),
                        "Fiyat": round(df_g["Close"].iloc[-1], 2),
                        "Günlük %": round(gunluk_deg, 2),
                        "Günlük Hacim": f"{hacim_lot:,}".replace(",", ".")
                    })
                except Exception:
                    continue
        except Exception:
            pass
        ilerleme.progress((p + 1) / toplam_paket)

    durum.empty()
    if sonuclar:
        st.success(f"Tüm kriterlere uyan {len(sonuclar)} hisse bulundu!")
        st.dataframe(pd.DataFrame(sonuclar), use_container_width=True, hide_index=True)
    else:
        st.warning("Seçili kriterlerin tamamına uyan hisse bulunamadı.")

