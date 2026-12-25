"""Menjalankan notebook, lalu mencatat prediksi jadwal terdekat."""
import json, os, pathlib
import pandas as pd
import plotly.graph_objects as go

go.Figure.show = lambda self: None
LIGA = os.getenv("LIGA", "E0")

g = {}
for c in json.load(open("liga_inggris_2026_27.ipynb", encoding="utf-8"))["cells"]:
    s = "".join(c["source"])
    if c["cell_type"] != "code" or "google.colab" in s and "to_csv" not in s:
        continue
    s = s.split("from google.colab")[0].replace('LIGA = "E0"', f'LIGA = "{LIGA}"')
    exec(s, g)

jadwal = pd.read_csv("https://www.football-data.co.uk/fixtures.csv", encoding="utf-8-sig")
jadwal = jadwal[jadwal.Div == LIGA].copy()
jadwal["Date"] = pd.to_datetime(jadwal.Date, dayfirst=True, format="mixed")
jadwal = jadwal[jadwal.Date >= pd.Timestamp.today().normalize()]
depan = jadwal[["Date", "HomeTeam", "AwayTeam"]].set_axis(["tanggal", "home", "away"], axis=1)
depan = depan.merge(g["pred"], on=["home", "away"])
depan["tanggal"] = depan.tanggal.dt.strftime("%Y-%m-%d")
depan.to_csv("jadwal.csv", index=False)

# rekam jejak: prediksi pertama untuk tiap laga tidak pernah ditimpa
log = pathlib.Path("riwayat.csv")
baru = depan.assign(dibuat=str(pd.Timestamp.today().date()))
if log.exists():
    baru = pd.concat([pd.read_csv(log), baru])
baru.drop_duplicates(["home", "away"], keep="first").to_csv(log, index=False)
print(len(depan), "laga terdekat diprediksi")
