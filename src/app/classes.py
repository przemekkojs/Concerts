from dataclasses import dataclass
from datetime import datetime

@dataclass
class Composer:
    id: int
    name: str
    surname: str
    country: str
    birth_date: datetime
    death_date: datetime


@dataclass
class Performer:
    id: int
    name: str
    surname: str
    country: str
    birth_date: datetime
    death_date: datetime


@dataclass
class Piece:
    id: int
    composer_id: int
    name: str
    opus: (str | None)      # could be eg. op. 1a
    number: (str | None)    # could be eg. no. 1b
    number_of_parts: int=1


@dataclass
class Repertoire:
    id: int
    pieces_ids: list[int]


@dataclass
class Concert:
    id: int
    name: str
    repertoire_id: int
    place_name: str
    address: str
    city: str
    country: str
    date_and_time: datetime
    performers_id: list[int]
    instrument: str
    description: str = ""
