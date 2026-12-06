import requests

for loss in (0, 14):
    p = dict(lat=32.23, lon=-7.94, peakpower=0.34, loss=loss,
             angle=30, aspect=0, outputformat="json")
    r = requests.get("https://re.jrc.ec.europa.eu/api/v5_2/PVcalc",
                     params=p, timeout=60).json()
    e = r["outputs"]["totals"]["fixed"]["E_y"]
    print(f"Pertes {loss} % : {e:.0f} kWh/an")