from dataclasses import dataclass
from datetime import datetime
from pydantic import BaseModel

@dataclass
class Composer(BaseModel):
    id: int
    name: str
    surname: str
    country: str
    birth_date: datetime
    death_date: datetime


@dataclass
class Performer(BaseModel):
    id: int
    name: str
    surname: str
    country: str
    birth_date: datetime
    death_date: datetime


@dataclass
class Piece(BaseModel):
    id: int
    composer_id: int
    name: str
    opus: (str | None)      # could be eg. op. 1a
    number: (str | None)    # could be eg. no. 1b
    number_of_parts: int=1


@dataclass
class Repertoire(BaseModel):
    id: int
    name: str
    pieces_ids: list[int]


@dataclass
class Concert(BaseModel):
    id: int
    name: str
    image_path: str
    repertoire_id: int
    place_name: str
    address: str
    city: str
    country: str
    date_and_time: datetime
    performers_id: list[int]
    instrument: str
    description: str = ""
