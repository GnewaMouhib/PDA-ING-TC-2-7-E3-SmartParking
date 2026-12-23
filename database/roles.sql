DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'parking_admin') THEN
        CREATE ROLE parking_admin;
    END IF;

    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'parking_app') THEN
        CREATE ROLE parking_app;
    END IF;

    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'parking_readonly') THEN
        CREATE ROLE parking_readonly;
    END IF;
END
$$;

GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO parking_admin;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO parking_admin;

GRANT SELECT, INSERT, UPDATE ON ALL TABLES IN SCHEMA public TO parking_app;
GRANT USAGE ON ALL SEQUENCES IN SCHEMA public TO parking_app;

GRANT SELECT ON ALL TABLES IN SCHEMA public TO parking_readonly;
