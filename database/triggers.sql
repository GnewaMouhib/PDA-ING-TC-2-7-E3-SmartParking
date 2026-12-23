CREATE OR REPLACE FUNCTION log_place_etat_change()
RETURNS TRIGGER AS $$
BEGIN
    IF OLD.etat IS DISTINCT FROM NEW.etat THEN
        INSERT INTO historique (place_id, ancien_etat, nouvel_etat)
        VALUES (NEW.id, OLD.etat, NEW.etat);
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_place_etat_change ON places;

CREATE TRIGGER trg_place_etat_change
AFTER UPDATE ON places
FOR EACH ROW
EXECUTE FUNCTION log_place_etat_change();
