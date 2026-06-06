#!/bin/bash
set -e

psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<-EOSQL
    CREATE DATABASE auth_db;
    CREATE DATABASE courses_db;
    CREATE DATABASE payments_db;
    CREATE DATABASE ai_db;
EOSQL