import requests, pandas as pd, matplotlib.pyplot as plt

def pvgis(lat=32.23, lon=-7.94, angle=30, year=2020):
    url = "https://re.jrc.ec.europa.eu/api/v5_2/seriescalc"
    p = dict(lat=lat, lon=lon, startyear=year, endyear=year,
             angle=angle, aspect=0, outputformat="json")
    h = requests.get(url, params=p, timeout=60).json()["outputs"]["hourly"]
    df = pd.DataFrame(h)
    df["time"] = pd.to_datetime(df["time"], format="%Y%m%d:%H%M")
    return df.set_index("time")

def puissance(df, A=1.7, eta=0.20, gamma=0.004, noct=45):
    G, Ta = df["G(i)"], df["T2m"]
    Tc = Ta + (noct - 20) / 800 * G
    return A * eta * G * (1 - gamma * (Tc - 25)) / 1000  # kW par panneau

for a in (0, 20, 30, 40):
    df = pvgis(angle=a)
    P = puissance(df)
    P0 = puissance(df, gamma=0)  # sans effet de la température
    fc = P.sum() / (0.34 * len(P)) * 100
    perte = (1 - P.sum() / P0.sum()) * 100
    print(f"{a}° : {P.sum():.0f} kWh/an | FC {fc:.1f} % | perte thermique {perte:.1f} %")
    P.resample("MS").sum().plot(label=f"{a}°")
plt.legend(); plt.ylabel("kWh/mois")
plt.savefig("figures/production_mensuelle.png", dpi=200)
plt.show()