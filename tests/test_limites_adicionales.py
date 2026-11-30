"""Pruebas adicionales de límites y validación."""

import pytest

from frc_incidents.domain import DomainValidationError, Incident
from frc_incidents.repositories import IncidentCsvRepository
from frc_incidents.service import PriorityPolicy


@pytest.mark.parametrize(
    ("amount", "urgent", "expected"),
    [
        (999.99, False, "LOW"),
        (1000, False, "MEDIUM"),
        (9999.99, False, "MEDIUM"),
        (10000, False, "HIGH"),
        (20, True, "HIGH"),
    ],
)
def test_limites_prioridad(amount, urgent, expected):
    incident = Incident("INC-LIMITE", "Descripción de prueba", amount, urgent)
    assert PriorityPolicy().calculate(incident) == expected


@pytest.mark.parametrize(
    ("incident_id", "description"),
    [
        ("   ", "Descripción válida"),
        ("INC-1", "Corta"),
    ],
)
def test_incident_rechaza_datos_invalidos(incident_id, description):
    with pytest.raises(DomainValidationError):
        Incident(incident_id, description, 0, False)


def test_csv_convierte_false_a_booleano(tmp_path):
    source = tmp_path / "incidents.csv"
    source.write_text(
        "incident_id,description,amount_eur,urgent\n"
        "INC-1,Descripción de prueba,30,false\n",
        encoding="utf-8",
    )

    incident = IncidentCsvRepository().load(source)[0]
    assert incident.urgent is False
