from dataclasses import dataclass
from abc import ABC, abstractmethod
from classes import Concert, Performer, Piece, Composer

@dataclass
class Filter:
    performers: list[Performer] | None = None
    countries: list[str] | None = None
    pieces: list[Piece] | None = None
    composers: list[Composer] | None = None
    instruments: list[str] | None = None


class Condition(ABC):
    def __init__(self, f: Filter):
        self.f = f

    @abstractmethod
    def check(self, c: Concert) -> bool:
        pass


class PerformersCondition(Condition):
    def check(self, c: Concert) -> bool:
        return (
            self.f.performers is None or
            any(p in c.performers for p in self.f.performers)
        )


class ComposersCondition(Condition):
    def check(self, c: Concert) -> bool:
        return (
            self.f.composers is None or
            any(comp in [p.composer for p in c.repertoire.pieces] for comp in self.f.composers)
        )


class PiecesCondition(Condition):
    def check(self, c: Concert) -> bool:
        return (
            self.f.pieces is None or
            any(p in c.repertoire.pieces for p in self.f.pieces)
        )


class CountryCondition(Condition):
    def check(self, c: Concert) -> bool:
        return (
            self.f.countries is None or
            c.country in self.f.countries
        )


class InstrumentsCondition(Condition):
    def check(self, c: Concert) -> bool:
        return (
            self.f.instruments is None or
            c.instrument in self.f.instruments
        )


def filter_concerts(concerts: list[Concert], f: Filter) -> list[Concert]:
    conditions = [
        PerformersCondition(f),
        ComposersCondition(f),
        PiecesCondition(f),
        CountryCondition(f),
        InstrumentsCondition(f),
    ]

    return [ 
        c for c in concerts
        if all(cond.check(c) for cond in conditions)
    ]
