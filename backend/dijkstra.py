import heapq


class Guidage:
    def __init__(self, graphe):
        self.graphe = graphe

    def place_la_plus_proche(self, depart, places_libres):
        # Chaque élément : (distance, noeud, chemin parcouru)
        file = [(0, depart, [depart])]
        visites = set()

        while file:
            # On prend le point le plus proche de l'entrée
            distance, noeud, chemin = heapq.heappop(file)

            # Si c'est une place libre, on a trouvé
            if noeud in places_libres:
                return {"place": noeud, "distance": distance, "chemin": chemin}

            if noeud in visites:
                continue
            visites.add(noeud)

            # On ajoute les voisins à explorer
            for voisin, poids in self.graphe.get(noeud, {}).items():
                if voisin not in visites:
                    heapq.heappush(
                        file, (distance + poids, voisin, chemin + [voisin])
                    )

        return None  # aucune place libre