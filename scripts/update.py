import json, urllib.request
from pathlib import Path

URL = "https://api.open-meteo.com/v1/forecast?latitude=-12.21&longitude=-76.93&current=temperature_2m,wind_speed_10m"
OUT = Path("docs/index.html")
STATE = Path("data/last.json")

with urllib.request.urlopen(URL, timeout=15) as r:
    data = json.loads(r.read().decode())["current"]

STATE.parent.mkdir(parents=True, exist_ok=True)
prev = json.loads(STATE.read_text()) if STATE.exists() else None

if data == prev:
    print("Sin cambios")
    raise SystemExit(0)

STATE.write_text(json.dumps(data, indent=2))
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(f"<h1>Clima</h1><pre>{json.dumps(data, indent=2)}</pre>\n")
print("Actualizado")
