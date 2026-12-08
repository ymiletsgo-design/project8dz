from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="SpaceStationsAPI")

stations = [
    {
        "id": 1,
        "name": "AgreatpalacenamedCosmicstation",
        "orbit": "Mars(planet)",
        "crew": 5,
    },
    {
        "id": 2,
        "name": "NotAMoon",
        "orbit": "Moon",
        "crew": 2,
    },
    {
        "id": 3,
        "name": "yzos",
        "orbit": "Mars(chocolate)",
        "crew": 7,
    },
]


class StationCreate(BaseModel):
    name: str
    orbit: str
    crew: int

class Station(BaseModel):
    id: int
    name: str
    orbit: str
    crew: int

@app.get("/stations", response_model=list[Station])
def get_stations():
    return stations


@app.post("/stations", response_model=Station, status_code=201)
def create_station(station: StationCreate):
    new_station = station.model_dump()
    new_station["id"] = len(stations) + 1
    stations.append(new_station)
    return new_station


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
