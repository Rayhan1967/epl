import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Analitik Liga Inggris", page_icon="⚽", layout="wide")
tabel, pred, adu, info = (pd.read_csv(f"{n}.csv") for n in ["tabel", "prediksi", "adu", "info"])

st.title(f"⚽ {info.liga[0]} 2026/27")
st.caption(f"Data sampai {info.tanggal[0]}. Sumber: football-data.co.uk. Prediksi bukan jaminan.")
t1, t2, t3 = st.tabs(["Peluang akhir musim", "Prediksi laga", "Kualitas model"])
zona = [c for c in tabel.columns if c.endswith("_%")]
with t1:
    st.plotly_chart(px.bar(tabel.sort_values(zona[0], ascending=False), x="tim", y=zona, barmode="group"))
    st.dataframe(tabel.sort_values("poin", ascending=False).round(2), hide_index=True)
with t2:
    daftar = sorted(tabel.tim)
    h = st.selectbox("Tuan rumah", daftar)
    a = st.selectbox("Tamu", [t for t in daftar if t != h])
    r = pred[(pred.home == h) & (pred.away == a)]
    if r.empty:
        st.info("Laga ini sudah dimainkan musim ini.")
    else:
        for kolom, label, nilai in zip(st.columns(3), [h, "Seri", a], r.iloc[0, 2:]):
            kolom.metric(label, f"{nilai:.0%}")
with t3:
    st.write("Log loss makin kecil makin baik.")
    st.dataframe(adu.round(3), hide_index=True)

st.subheader("Laga terdekat")
try:
    st.dataframe(pd.read_csv("jadwal.csv").round(2), hide_index=True)
except (FileNotFoundError, pd.errors.EmptyDataError):
    st.info("Jadwal belum tersedia.")
