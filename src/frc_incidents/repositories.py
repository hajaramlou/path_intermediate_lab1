"""Lectura de incidencias y datos de entrenamiento desde archivos CSV."""

import csv
from pathlib import Path

from .domain import Incident


def _as_bool(value: str) -> bool:
    """Convierte true o false a un valor booleano."""
    normalized = value.strip().lower()
    if normalized not in {"true", "false"}:
        raise ValueError("urgent debe ser true o false")
    return normalized == "true"


class IncidentCsvRepository:
    """Lee incidencias y las convierte en objetos del dominio."""

    def load(self, path: str | Path) -> list[Incident]:
        with Path(path).open(encoding="utf-8", newline="") as handle:
            return [
                Incident(
                    incident_id=row["incident_id"],
                    description=row["description"],
                    amount_eur=float(row["amount_eur"]),
                    urgent=_as_bool(row["urgent"]),
                )
                for row in csv.DictReader(handle)
            ]


class TrainingCsvRepository:
    """Lee los ejemplos de entrenamiento como pares de texto y categoría."""

    def load(self, path: str | Path) -> list[tuple[str, str]]:
        with Path(path).open(encoding="utf-8", newline="") as handle:
            return [
                (row["text"], row["category"])
                for row in csv.DictReader(handle)
            ]
