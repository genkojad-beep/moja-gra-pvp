from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Tu przechowujemy dane o graczach
data_p1 = {"x": 100, "y": 100, "hp": 100}
data_p2 = {"x": 500, "y": 100, "hp": 100}

@app.get("/")
async def root():
    return {"status": "Serwer PvP Działa!"}

@app.post("/update/{player_id}")
async def update(player_id: int, x: int, y: int, hp: int):
    global data_p1, data_p2
    if player_id == 1:
        data_p1 = {"x": x, "y": y, "hp": hp}
        return data_p2 # Zwraca pozycję przeciwnika
    else:
        data_p2 = {"x": x, "y": y, "hp": hp}
        return data_p1 # Zwraca pozycję przeciwnika