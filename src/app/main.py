from db import Base, engine
import os

from db_add import get_solo_concerts, get_concerts_with_performer,\
                   get_concerts_with_performers, get_concerts_with_piece,\
                   get_concerts_with_pieces

from db import save_composer, save_concert, save_performer, save_piece, save_repertoire
from classes import Concert, Composer, Performer, Piece, Repertoire

import json
from fastapi import FastAPI, Body, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/concerts/solo")
def e_get_solo_concerts():
    try:
        sc = get_solo_concerts()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/concerts/with/perf")
def e_get_concerts_with_performer(perf_id: int):
    try:
        cwp = get_concerts_with_performer(perf_id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("concerts/with/perfs")
def e_get_concerts_with_performers(perf_ids: list[int]):
    try:
        cwp = get_concerts_with_performers(perf_ids)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/concerts/with/piece")
def e_get_concerts_with_piece(p_id: int):
    try:
        cwp = get_concerts_with_piece(p_id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/concerts/with/pieces")
def e_get_concerts_with_pieces(p_ids: list[int]):
    try:
        cwp = get_concerts_with_pieces(p_ids)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/composer")
def e_save_composer(data: Composer):
    try:
        save_composer(data)

        return {
            "status": 200,
            "ok": True
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/performer")
def e_save_performer(data: Performer):
    try:
        save_performer(data)

        return {
            "status": 200,
            "ok": True
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/concert")
def e_save_concert(data: Concert):
    try:
        save_concert(data)

        return {
            "status": 200,
            "ok": True
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/piece")
def e_save_piece(data: Piece):
    try:
        save_piece(data)

        return {
            "status": 200,
            "ok": True
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/repertoire")
def e_save_repertoire(data: Repertoire):
    try:
        save_repertoire(data)

        return {
            "status": 200,
            "ok": True
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == '__main__':
    if not os.path.exists('db/concerts.db'):
        print("Creating database...")
        Base.metadata.create_all(engine)
        print("Database created.")
    else:
        print("Database already exists.")
