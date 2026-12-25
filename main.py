from pathlib import Path
from backend.models import Parking

if __name__ == "__main__":
    parking = Parking.charger(Path(__file__).parent / "data" / "parking.json")
    print(f"Entrée : {parking.entree}")
    print(f"Nœuds : {len(parking.graphe.adjacence)}")
    print(f"Places : {len(parking.places)}")
    print(f"Places libres : {len(parking.places_libres())}")
