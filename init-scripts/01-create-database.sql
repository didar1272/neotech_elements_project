DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_database WHERE datname = 'sds_inventory') THEN
        CREATE DATABASE sds_inventory;
    END IF;
END
$$;
