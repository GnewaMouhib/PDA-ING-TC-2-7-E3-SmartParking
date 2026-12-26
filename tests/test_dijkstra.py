from backend.dijkstra import Guidage

# Petit parking d'exemple : E1 = entrée, I = intersections, P = places
GRAPHE = {
    "E1": {"I1": 10},
    "I1": {"P1": 5, "I2": 8},
    "I2": {"P2": 2},
}


def test_place_la_plus_proche():
    resultat = Guidage(GRAPHE).place_la_plus_proche("E1", {"P1", "P2"})
    assert resultat["place"] == "P1"
    assert resultat["distance"] == 15


def test_place_suivante_si_p1_occupee():
    resultat = Guidage(GRAPHE).place_la_plus_proche("E1", {"P2"})
    assert resultat["place"] == "P2"
    assert resultat["chemin"] == ["E1", "I1", "I2", "P2"]


def test_parking_complet():
    assert Guidage(GRAPHE).place_la_plus_proche("E1", set()) is None