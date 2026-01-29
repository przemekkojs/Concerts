from db import get_concerts, get_repertoire
from classes import Concert, Repertoire

def get_solo_concerts() -> list[Concert]:
    result:list[Concert] = []

    for c in get_concerts():
        if len(c.performers_id) == 1:
            result.append(c)

    return result

def get_concerts_with_performers(performers_ids: list[int]) -> list[Concert]:
    all_concerts = get_concerts()
    result:list[Concert] = []

    for c in all_concerts:
        if all(p_id in c.performers_id for p_id in performers_ids):
            result.append(c)

    return result

def get_concerts_with_performer(performer_id: int) -> list[Concert]:
    return get_concerts_with_performers([performer_id])

def get_concerts_with_performer_count(performer_id: int) -> int:
    return len(get_concerts_with_performer(performer_id))

def get_concerts_with_pieces(pieces_ids: list[int]) -> list[Concert]:
    all_concerts = get_concerts()
    result:list[Concert] = []

    for c in all_concerts:
        repertoire: Repertoire = get_repertoire(c.repertoire_id)
        if all(p_id in repertoire.pieces_ids for p_id in pieces_ids):
            result.append(c)

    return result

def get_concerts_with_piece(piece_id: int) -> list[Concert]:
    return get_concerts_with_pieces([piece_id])

def get_concerts_with_piece_count(piece_id: int) -> list[Concert]:
    return len(get_concerts_with_piece(piece_id))
