from dataclasses import dataclass

@dataclass
class Stazione:
    id: int
    nome: str
    localita: str
    altitudine: int
    binari: int
    attiva: bool

    def __str__(self):
        return f"{self.nome} ({self.localita})"

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other):
        if isinstance(other, Stazione):
            return self.id == other.id
        return False