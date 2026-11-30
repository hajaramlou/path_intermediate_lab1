"""Clasificación, cálculo de prioridad y exportación de resultados."""

import json
from dataclasses import asdict
from pathlib import Path
from typing import Protocol

from .domain import Incident, Prediction


class Classifier(Protocol):
    """Contrato mínimo de un clasificador compatible."""

    def predict(self, text: str) -> tuple[str, float]: ...


class PriorityPolicy:
    """Calcula la prioridad a partir de la urgencia y el importe."""

    def calculate(self, incident: Incident) -> str:
        if incident.urgent or incident.amount_eur >= 10_000:
            return "HIGH"
        if incident.amount_eur >= 1_000:
            return "MEDIUM"
        return "LOW"


class IncidentClassificationService:
    """Combina el clasificador con la política de prioridad."""

    def __init__(
        self,
        classifier: Classifier,
        priority_policy: PriorityPolicy,
    ) -> None:
        self.classifier = classifier
        self.priority_policy = priority_policy

    def classify(self, incident: Incident) -> Prediction:
        category, confidence = self.classifier.predict(incident.description)
        priority = self.priority_policy.calculate(incident)

        if incident.urgent:
            reason = "la incidencia está marcada como urgente"
        elif incident.amount_eur >= 10_000:
            reason = "el importe es igual o superior a 10.000 EUR"
        elif incident.amount_eur >= 1_000:
            reason = "el importe está entre 1.000 y 10.000 EUR"
        else:
            reason = "el importe es inferior a 1.000 EUR y no es urgente"

        explanation = (
            f"Categoría sugerida: {category}, con confianza {confidence:.4f}; "
            f"prioridad {priority} porque {reason}."
        )

        return Prediction(
            incident_id=incident.incident_id,
            category=category,
            confidence=confidence,
            priority=priority,
            explanation=explanation,
        )

    def classify_all(self, incidents: list[Incident]) -> list[Prediction]:
        return [self.classify(incident) for incident in incidents]


class JsonPredictionWriter:
    """Escribe las predicciones en un archivo JSON UTF-8."""

    def write(self, predictions: list[Prediction], path: str | Path) -> None:
        destination = Path(path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(
            json.dumps(
                [asdict(item) for item in predictions],
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
