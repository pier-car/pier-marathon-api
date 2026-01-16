from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

# Il tuo database maniacale
programma = {
    "2026-01-19": {"attività": "🏋️ PALESTRA", "focus": "Ginocchia: Squat Bulgaro TUT 3-1-1-0", "supps": "5g Creatina"},
    "2026-01-20": {"attività": "🏃 CORSA", "focus": "6km @ 5:50 - Cadenza 180", "supps": "Creatina + Proteine"},
}

@app.get("/", response_class=HTMLResponse)
def home():
    return "<h1>PIER MISSION 1:36</h1><p>App attiva su Vercel. Power BI connesso.</p>"

@app.get("/data")
def get_data():
    # Power BI punterà a: https://tuo-progetto.vercel.app/data
    return [
        {"data": "2026-01-19", "km": 0, "dolore": 1, "ritmo": 0},
        {"data": "2026-01-20", "km": 6, "dolore": 2, "ritmo": 5.50}
    ]