from fastapi import FastAPI
from backend.dijkstra import Guidage

app = FastAPI()

# Données d'exemple, à remplacer plus tard par celles de Sarra et Mouhib
GRAPHE = {
    "E1": {"I1": 10},
    "I1": {"P1": 5, "I2": 8},
    "I2": {"P2": 2},
}
PLACES_LIBRES = {"P1", "P2"}


@app.get("/guidage")
def guidage():
    resultat = Guidage(GRAPHE).place_la_plus_proche("E1", PLACES_LIBRES)
    return resultat or {"message": "Parking complet"}