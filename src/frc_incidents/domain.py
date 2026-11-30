"""Entidades de dominio y validaciones de incidencias."""

from dataclasses import dataclass


class DomainValidationError(ValueError):
    """Indica que un dato no cumple las reglas del dominio."""


@dataclass(frozen=True)
class Incident:
    """Incidencia validada que puede entrar en el clasificador."""

    incident_id: str
    description: str
    amount_eur: float
    urgent: bool

    def __post_init__(self) -> None:
        if not self.incident_id.strip():
            raise DomainValidationError("incident_id no puede estar vacío")
        if len(self.description.strip()) < 10:
            raise DomainValidationError(
                "description debe tener al menos 10 caracteres"
            )
        if self.amount_eur < 0:
            raise DomainValidationError("amount_eur no puede ser negativo")


@dataclass(frozen=True)
class Prediction:
    """Predicción que se entrega para revisión humana."""

    incident_id: str
    category: str
    confidence: float
    priority: str
    explanation: str

    def __post_init__(self) -> None:
        if not 0 <= self.confidence <= 1:
            raise DomainValidationError("confidence debe estar entre 0 y 1")
        if self.priority not in {"LOW", "MEDIUM", "HIGH"}:
            raise DomainValidationError(
                "priority debe ser LOW, MEDIUM o HIGH"
            )
