-- Se ejecuta automáticamente la primera vez que se levanta el contenedor
-- de Postgres (montado en /docker-entrypoint-initdb.d/).

CREATE TABLE IF NOT EXISTS visitantes (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    correo VARCHAR(150) NOT NULL,
    categoria_entrada VARCHAR(50) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);
