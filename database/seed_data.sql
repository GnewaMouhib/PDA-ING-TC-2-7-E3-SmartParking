INSERT INTO zones (nom) VALUES
    ('Zone A'),
    ('Zone B');

INSERT INTO places (code, etat, zone_id, noeud_id)
SELECT v.code, v.etat, z.id, v.noeud_id
FROM (VALUES
    ('P1', 'LIBRE', 'Zone A', 'P1'),
    ('P2', 'LIBRE', 'Zone A', 'P2'),
    ('P3', 'OCCUPEE', 'Zone A', 'P3'),
    ('P4', 'LIBRE', 'Zone A', 'P4'),
    ('P5', 'LIBRE', 'Zone A', 'P5'),
    ('P6', 'LIBRE', 'Zone A', 'P6'),
    ('P7', 'LIBRE', 'Zone A', 'P7'),
    ('P8', 'LIBRE', 'Zone A', 'P8'),
    ('P9', 'LIBRE', 'Zone B', 'P9'),
    ('P10', 'LIBRE', 'Zone B', 'P10'),
    ('P11', 'OCCUPEE', 'Zone B', 'P11'),
    ('P12', 'LIBRE', 'Zone B', 'P12'),
    ('P13', 'LIBRE', 'Zone B', 'P13'),
    ('P14', 'LIBRE', 'Zone B', 'P14'),
    ('P15', 'LIBRE', 'Zone B', 'P15'),
    ('P16', 'LIBRE', 'Zone B', 'P16')
) AS v(code, etat, zone_nom, noeud_id)
JOIN zones z ON z.nom = v.zone_nom;

INSERT INTO capteurs (reference, actif, place_id)
SELECT v.reference, TRUE, p.id
FROM (VALUES
    ('C01', 'P1'),
    ('C02', 'P2'),
    ('C03', 'P3'),
    ('C04', 'P4'),
    ('C05', 'P5'),
    ('C06', 'P6'),
    ('C07', 'P7'),
    ('C08', 'P8'),
    ('C09', 'P9'),
    ('C10', 'P10'),
    ('C11', 'P11'),
    ('C12', 'P12'),
    ('C13', 'P13'),
    ('C14', 'P14'),
    ('C15', 'P15'),
    ('C16', 'P16')
) AS v(reference, place_code)
JOIN places p ON p.code = v.place_code;
