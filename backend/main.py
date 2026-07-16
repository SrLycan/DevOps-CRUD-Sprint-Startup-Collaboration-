import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI(title="API Registro Centro Cultural Inteligente")

# CORS abierto porque el frontend se sirve desde el mismo dominio via Nginx,
# pero lo dejamos flexible por si se prueba en local.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Credenciales SIEMPRE desde variables de entorno (nunca quemadas en el código)
DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "cultural_center")
DB_USER = os.getenv("DB_USER", "admin")
DB_PASSWORD = os.getenv("DB_PASSWORD", "changeme")


def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        cursor_factory=RealDictCursor,
    )


class Visitante(BaseModel):
    nombre: str
    correo: str
    categoria_entrada: str


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/visitantes")
def crear_visitante(visitante: Visitante):
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO visitantes (nombre, correo, categoria_entrada)
            VALUES (%s, %s, %s)
            RETURNING id, nombre, correo, categoria_entrada, created_at;
            """,
            (visitante.nombre, visitante.correo, visitante.categoria_entrada),
        )
        nuevo = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        return nuevo
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/visitantes")
def listar_visitantes():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "SELECT id, nombre, correo, categoria_entrada, created_at FROM visitantes ORDER BY id DESC;"
        )
        registros = cur.fetchall()
        cur.close()
        conn.close()
        return registros
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
