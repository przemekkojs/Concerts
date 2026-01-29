from classes import Concert, Performer, Piece, Composer, Repertoire
from datetime import datetime

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship

engine = create_engine("sqlite:///db/concerts.db", echo=False)
Session = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass


class ComposerDB(Base):
    __tablename__ = "composer"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)
    country = Column(String, nullable=False)
    birth_date = Column(DateTime, nullable=False)
    death_date = Column(DateTime)


class PerformerDB(Base):
    __tablename__ = "performer"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)
    country = Column(String, nullable=False)
    birth_date = Column(DateTime, nullable=False)
    death_date = Column(DateTime)


class PieceDB(Base):
    __tablename__ = "piece"

    id = Column(Integer, primary_key=True)
    composer_id = Column(Integer, ForeignKey("composer.id"), nullable=False)
    name = Column(String, nullable=False)
    opus = Column(String)
    number = Column(String)
    number_of_parts = Column(Integer, default=1)

    composer = relationship("ComposerDB")

repertoire_piece = Table(
    "repertoire_piece",
    Base.metadata,
    Column("repertoire_id", ForeignKey("repertoire.id")),
    Column("piece_id", ForeignKey("piece.id"))
)


class RepertoireDB(Base):
    __tablename__ = "repertoire"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    pieces = relationship(
        "PieceDB",
        secondary=repertoire_piece,
        cascade="all, delete"
    )

concert_performer = Table(
    "concert_performer",
    Base.metadata,
    Column("concert_id", ForeignKey("concert.id")),
    Column("performer_id", ForeignKey("performer.id"))
)


class ConcertDB(Base):
    __tablename__ = "concert"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    repertoire_id = Column(Integer, ForeignKey("repertoire.id"), nullable=False)
    image_path = Column(String, nullable=False)
    place_name = Column(String, nullable=False)
    address = Column(String, nullable=False)
    city = Column(String, nullable=False)
    country = Column(String, nullable=False)
    date_and_time = Column(DateTime, nullable=False)
    description = Column(String, nullable=False)
    instrument = Column(String, nullable=False)

    repertoire = relationship("RepertoireDB")

    performers = relationship(
        "PerformerDB",
        secondary=concert_performer,
        cascade="all, delete"
    )


def composer_from_db(c: ComposerDB) -> Composer:
    return Composer(
        id=c.id,
        name=c.name,
        surname=c.surname,
        country=c.country,
        birth_date=c.birth_date,
        death_date=c.death_date
    )

def performer_from_db(p: PerformerDB) -> Performer:
    return Performer(
        id=p.id,
        name=p.name,
        surname=p.surname,
        country=p.country,
        birth_date=p.birth_date,
        death_date=p.death_date
    )

def piece_from_db(p: PieceDB) -> Piece:
    return Piece(
        id=p.id,
        composer_id=p.composer_id,
        name=p.name,
        opus=p.opus,
        number=p.number,
        number_of_parts=p.number_of_parts
    )

def repertoire_from_db(r: RepertoireDB) -> Repertoire:
    return Repertoire(
        id=r.id,
        name=r.name,
        pieces_ids=[p.id for p in r.pieces]
    )

def concert_from_db(c: ConcertDB) -> Concert:
    return Concert(
        id=c.id,
        name=c.name,
        repertoire_id=c.repertoire_id,
        image_path=c.image_path,
        place_name=c.place_name,
        address=c.address,
        city=c.city,
        country=c.country,
        date_and_time=c.date_and_time,
        performers_id=[p.id for p in c.performers],
        description=c.description or "",
        instrument=c.instrument
    )


def get_composers() -> list[Composer]:
    with Session() as s:
        return [composer_from_db(c) for c in s.query(ComposerDB).all()]

def get_performers() -> list[Performer]:
    with Session() as s:
        return [performer_from_db(p) for p in s.query(PerformerDB).all()]

def get_pieces() -> list[Piece]:
    with Session() as s:
        return [piece_from_db(p) for p in s.query(PieceDB).all()]

def get_repertoires() -> list[Repertoire]:
    with Session() as s:
        return [repertoire_from_db(r) for r in s.query(RepertoireDB).all()]

def get_concerts() -> list[Concert]:
    with Session() as s:
        concerts = s.query(ConcertDB).all()
        return [concert_from_db(c) for c in concerts]


def _upsert(session, model, obj_id):
    if obj_id is None:
        return model()
    
    return session.get(model, obj_id) or model()

def save_composer(composer: Composer) -> None:
    with Session() as s:
        db = _upsert(s, ComposerDB, composer.id)

        db.name = composer.name
        db.surname = composer.surname
        db.country = composer.country
        db.birth_date = composer.birth_date
        db.death_date = composer.death_date

        s.add(db)
        s.commit()

def save_performer(performer: Performer) -> None:
    with Session() as s:
        db = _upsert(s, PerformerDB, performer.id)

        db.name = performer.name
        db.surname = performer.surname
        db.country = performer.country
        db.birth_date = performer.birth_date
        db.death_date = performer.death_date

        s.add(db)
        s.commit()

def save_piece(piece: Piece) -> None:
    with Session() as s:
        db = _upsert(s, PieceDB, piece.id)

        db.composer_id = piece.composer_id
        db.name = piece.name
        db.opus = piece.opus
        db.number = piece.number
        db.number_of_parts = piece.number_of_parts

        s.add(db)
        s.commit()

def save_repertoire(repertoire: Repertoire) -> None:
    with Session() as s:
        db = _upsert(s, RepertoireDB, repertoire.id)

        db.pieces.clear()
        for pid in repertoire.pieces_ids:
            piece = s.get(PieceDB, pid)
            if piece:
                db.pieces.append(piece)

        s.add(db)
        s.commit()

def save_concert(concert: Concert) -> None:
    with Session() as s:
        db = _upsert(s, ConcertDB, concert.id)

        db.name = concert.name
        db.repertoire_id = concert.repertoire_id
        db.place_name = concert.place_name
        db.address = concert.address
        db.city = concert.city
        db.country = concert.country
        db.date_and_time = concert.date_and_time
        db.description = concert.description
        db.instrument = concert.instrument

        db.performers.clear()
        for pid in concert.performers_id:
            performer = s.get(PerformerDB, pid)
            if performer:
                db.performers.append(performer)

        s.add(db)
        s.commit()


def delete_composer(composer_id: int) -> None:
    with Session() as s:
        obj = s.get(ComposerDB, composer_id)
        if obj:
            s.delete(obj)
            s.commit()

def delete_performer(performer_id: int) -> None:
    with Session() as s:
        obj = s.get(PerformerDB, performer_id)
        if obj:
            s.delete(obj)
            s.commit()

def delete_piece(piece_id: int) -> None:
    with Session() as s:
        obj = s.get(PieceDB, piece_id)
        if obj:
            s.delete(obj)
            s.commit()

def delete_repertoire(repertoire_id: int) -> None:
    with Session() as s:
        obj = s.get(RepertoireDB, repertoire_id)
        if obj:
            s.delete(obj)
            s.commit()

def delete_concert(concert_id: int) -> None:
    with Session() as s:
        obj = s.get(ConcertDB, concert_id)
        if obj:
            s.delete(obj)
            s.commit()


def get_by_id(id: int, func):
    all_objects = func()

    for o in all_objects:
        if o.id == id:
            return o
        
    return None

def get_by_name(name: str, func) -> list:
    all_objects = func()
    result:list = []

    for o in all_objects:
        if o.name == name:
            result.append(o)

    return result


def get_concert(id: int) -> (Concert | None):
    return get_by_id(id, get_concerts)

def get_performer(id: int) -> (Performer | None):
    return get_by_id(id, get_performers)

def get_piece(id: int) -> (Piece | None):
    return get_by_id(id, get_pieces)

def get_composer(id: int) -> (Composer | None):
    return get_by_id(id, get_composers)

def get_repertoire(id: int) -> (Repertoire | None):
    return get_by_id(id, get_repertoires)


def get_concerts_by_name(name: str) -> list[Concert]:
    return get_by_name(name, get_concerts)

def get_performers_by_name(name: str) -> list[Performer]:
    return get_by_name(name, get_performers)

def get_composers_by_name(name: str) -> list[Composer]:
    return get_by_name(name, get_composers)

def get_pieces_by_name(name: str) -> list[Piece]:
    return get_by_name(name, get_pieces)
