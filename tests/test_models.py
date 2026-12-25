import json
from pathlib import Path
import tempfile
import unittest
from backend.models import EtatPlace, Graphe, Parking

DATA = Path(__file__).resolve().parents[1] / "data" / "parking.json"


class TestParking(unittest.TestCase):
    def test_chargement(self):
        p = Parking.charger(DATA)
        self.assertEqual(p.entree, "E1")
        self.assertEqual(len(p.places), 16)
        self.assertEqual(len(p.graphe.adjacence), 21)
        self.assertEqual(len(p.places_libres()), 13)
        self.assertEqual(p.places["P9"].zone, "B")

    def test_arete_symetrique(self):
        g = Parking.charger(DATA).graphe
        self.assertEqual(g.voisins("E1")["I1"], g.voisins("I1")["E1"])

    def test_etat(self):
        p = Parking.charger(DATA)
        p.places["P2"].changer_etat(EtatPlace.OCCUPEE)
        self.assertEqual(len(p.places_libres()), 12)

    def test_aretes_invalides(self):
        g = Graphe()
        g.ajouter_noeud("A")
        g.ajouter_noeud("B")
        for distance in [0, -1, float("inf"), float("nan")]:
            with self.assertRaises(ValueError):
                g.ajouter_arete("A", "B", distance)
        with self.assertRaises(ValueError):
            g.ajouter_arete("A", "X", 2)

    def test_place_inconnue(self):
        data = json.loads(DATA.read_text(encoding="utf-8"))
        data["places"][0]["noeud_id"] = "X"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "parking.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ValueError):
                Parking.charger(path)

    def test_observer(self):
        p = Parking.charger_graphe(DATA)
        p.changer_etat("P2", EtatPlace.OCCUPEE)
        self.assertEqual(len(p.changements), 1)
        event = p.changements[0]
        self.assertEqual((event.place_code, event.ancien, event.nouveau),
                         ("P2", EtatPlace.LIBRE, EtatPlace.OCCUPEE))
        p.changer_etat("P2", "OCCUPEE")
        self.assertEqual(len(p.changements), 1)

    def test_notification_directe(self):
        p = Parking.charger_graphe(DATA)
        p.places["P2"].changer_etat("OCCUPEE")
        self.assertEqual(p.changements[0].place_code, "P2")

    def test_etat_invalide(self):
        p = Parking.charger_graphe(DATA)
        with self.assertRaises(ValueError):
            p.changer_etat("P2", "INVALIDE")
        with self.assertRaises(ValueError):
            p.changer_etat("P99", "LIBRE")
        self.assertEqual(p.changements, [])

    def test_voisins_copie(self):
        g = Parking.charger_graphe(DATA).graphe
        voisins = g.voisins("E1")
        voisins.clear()
        self.assertIn("I1", g.voisins("E1"))
        with self.assertRaises(ValueError):
            g.voisins("X")

    def test_identifiants(self):
        p = Parking.charger_graphe(DATA)
        self.assertEqual(len({place.id for place in p.places.values()}), 16)
