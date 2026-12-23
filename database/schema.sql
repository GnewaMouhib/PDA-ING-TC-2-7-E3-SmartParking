CREATE TABLE zones (
    id SERIAL PRIMARY KEY,
    nom VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE places (
    id SERIAL PRIMARY KEY,
    code VARCHAR(10) NOT NULL UNIQUE,
    etat VARCHAR(20) NOT NULL DEFAULT 'LIBRE' CHECK (etat IN ('LIBRE', 'OCCUPEE')),
    zone_id INT NOT NULL REFERENCES zones(id) ON DELETE CASCADE,
    noeud_id VARCHAR(10) NOT NULL UNIQUE
);

CREATE TABLE capteurs (
    id SERIAL PRIMARY KEY,
    reference VARCHAR(20) NOT NULL UNIQUE,
    actif BOOLEAN NOT NULL DEFAULT TRUE,
    place_id INT NOT NULL UNIQUE REFERENCES places(id) ON DELETE CASCADE
);

CREATE TABLE historique (
    id SERIAL PRIMARY KEY,
    place_id INT NOT NULL REFERENCES places(id) ON DELETE CASCADE,
    ancien_etat VARCHAR(20),
    nouvel_etat VARCHAR(20) NOT NULL,
    date_changement TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE VIEW v_occupation_zones AS
SELECT
    z.nom AS zone_nom,
    COUNT(p.id) AS total_places,
    COUNT(p.id) FILTER (WHERE p.etat = 'OCCUPEE') AS places_occupees,
    COUNT(p.id) FILTER (WHERE p.etat = 'LIBRE') AS places_libres,
    CASE
        WHEN COUNT(p.id) = 0 THEN 0.00
        ELSE ROUND((COUNT(p.id) FILTER (WHERE p.etat = 'OCCUPEE')::NUMERIC / COUNT(p.id)) * 100, 2)
    END AS taux_occupation
FROM zones z
LEFT JOIN places p ON p.zone_id = z.id
GROUP BY z.id, z.nom
ORDER BY z.nom;
