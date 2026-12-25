from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from collections.abc import Callable
import json
import math
from pathlib import Path


class EtatPlace(str, Enum):
    LIBRE = "LIBRE"
    OCCUPEE = "OCCUPEE"


Observateur = Callable[["Place", EtatPlace, EtatPlace], None]


@dataclass
class Place:
    id: int
    code: str
    etat: EtatPlace
    zone: str
    noeud_id: str
    _observateurs: list[Observateur] = field(default_factory=list, init=False, repr=False, compare=False)

    def abonner(self, observateur: Observateur) -> None:
        if observateur not in self._observateurs:
            self._observateurs.append(observateur)

    def changer_etat(self, etat: EtatPlace | str) -> None:
        nouveau = EtatPlace(etat)
        ancien = self.etat
        if ancien == nouveau:
            return
        self.etat = nouveau
        for observateur in tuple(self._observateurs):
            observateur(self, ancien, nouveau)


class Graphe:
    """Graphe non orienté pondéré, distances en mètres."""
    def __init__(self) -> None:
        self._adj: dict[str, dict[str, float]] = {}

    @property
    def adjacence(self) -> dict[str, dict[str, float]]:
        return {n: dict(v) for n, v in self._adj.items()}

    def ajouter_noeud(self, noeud: str) -> None:
        if not isinstance(noeud, str) or not noeud.strip() or noeud in self._adj:
            raise ValueError(f"Nœud invalide ou dupliqué : {noeud}")
        self._adj[noeud] = {}

    def ajouter_arete(self, a: str, b: str, distance: float) -> None:
        if a not in self._adj or b not in self._adj or a == b:
            raise ValueError("Extrémités invalides")
        if isinstance(distance, bool) or not isinstance(distance, (int, float)) or not math.isfinite(distance) or distance <= 0:
            raise ValueError("Distance positive et finie requise")
        if b in self._adj[a]:
            raise ValueError("Arête dupliquée")
        self._adj[a][b] = float(distance)
        self._adj[b][a] = float(distance)

    def voisins(self, noeud: str) -> dict[str, float]:
        if noeud not in self._adj:
            raise ValueError(f"Nœud inconnu : {noeud}")
        return dict(self._adj[noeud])


@dataclass
class Trajet:
    noeuds: list[str]
    distance: float
    place_code: str | None = None


@dataclass(frozen=True)
class ChangementEtat:
    place_code: str
    ancien: EtatPlace
    nouveau: EtatPlace


@dataclass
class Parking:
    entree: str
    graphe: Graphe
    places: dict[str, Place] = field(default_factory=dict, init=False)
    changements: list[ChangementEtat] = field(default_factory=list, init=False)

    def ajouter_place(self, place: Place) -> None:
        if place.code in self.places or any(p.id == place.id for p in self.places.values()):
            raise ValueError("Code ou identifiant de place dupliqué")
        if place.noeud_id not in self.graphe.adjacence:
            raise ValueError("Nœud de place inconnu")
        if any(p.noeud_id == place.noeud_id for p in self.places.values()):
            raise ValueError("Nœud de place dupliqué")
        self.places[place.code] = place
        place.abonner(self._notifier)

    def _notifier(self, place: Place, ancien: EtatPlace, nouveau: EtatPlace) -> None:
        self.changements.append(ChangementEtat(place.code, ancien, nouveau))

    @classmethod
    def charger_graphe(cls, fichier: str | Path) -> Parking:
        donnees = json.loads(Path(fichier).read_text(encoding="utf-8"))
        graphe = Graphe()
        for noeud in donnees["noeuds"]:
            graphe.ajouter_noeud(noeud)
        for a, b, distance in donnees["aretes"]:
            graphe.ajouter_arete(a, b, distance)
        entree = donnees["entree"]
        if entree not in graphe.adjacence:
            raise ValueError("Entrée absente du graphe")
        parking = cls(entree, graphe)
        for item in donnees["places"]:
            parking.ajouter_place(Place(item["id"], item["code"], EtatPlace(item["etat"]), item["zone"], item["noeud_id"]))
        return parking

    @classmethod
    def charger(cls, fichier: str | Path) -> Parking:
        return cls.charger_graphe(fichier)

    def places_libres(self) -> list[Place]:
        return [p for p in self.places.values() if p.etat == EtatPlace.LIBRE]

    def changer_etat(self, code: str, etat: EtatPlace | str) -> None:
        if code not in self.places:
            raise ValueError(f"Place inconnue : {code}")
        self.places[code].changer_etat(etat)
