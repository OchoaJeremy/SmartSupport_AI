
import pytest

from ai_engine import analyze_request
from automation import export_report
from database import (
    init_db,
    create_ticket,
    list_tickets,
    update_ticket_status,
    get_stats,
)


@pytest.fixture
def test_database(tmp_path, monkeypatch):
    import database

    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "test_smartsupport.db"
    )
    init_db()
    return database


def test_demo_analysis_returns_required_fields(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    result = analyze_request(
        "No puedo ingresar a mi cuenta y olvidé mi contraseña"
    )

    assert result["category"] == "Acceso a la cuenta"
    assert result["priority"] in ["Alta", "Media", "Baja"]
    assert result["suggested_reply"]
    assert result["source"] == "demo"


def test_create_and_list_ticket(test_database):
    analysis = {
        "category": "Acceso a la cuenta",
        "priority": "Alta",
        "summary": "No puede ingresar",
        "suggested_reply": "Revisaremos el caso",
        "source": "demo",
    }

    ticket_id = create_ticket(
        "Ana",
        "Problema de acceso",
        "No puedo ingresar",
        analysis
    )

    tickets = list_tickets()

    assert ticket_id == 1
    assert len(tickets) == 1
    assert tickets[0]["customer"] == "Ana"
    assert tickets[0]["priority"] == "Alta"


def test_update_ticket_status(test_database):
    analysis = {
        "category": "Otros",
        "priority": "Media",
        "summary": "Consulta",
        "suggested_reply": "Gracias",
        "source": "demo",
    }

    ticket_id = create_ticket(
        "Carlos", "Consulta", "Necesito ayuda", analysis
    )

    update_ticket_status(ticket_id, "Resuelta")

    assert list_tickets()[0]["status"] == "Resuelta"


def test_invalid_status_is_rejected(test_database):
    with pytest.raises(ValueError):
        update_ticket_status(1, "Cancelada")


def test_dashboard_statistics(test_database):
    analysis = {
        "category": "Acceso a la cuenta",
        "priority": "Alta",
        "summary": "No puede ingresar",
        "suggested_reply": "Revisaremos",
        "source": "demo",
    }

    create_ticket("Ana", "Acceso", "Problema", analysis)

    stats = get_stats()

    assert stats["total"] == 1
    assert stats["resolved"] == 0
    assert stats["open"] == 1
    assert stats["high"] == 1


def test_report_export_has_csv_header():
    data = export_report([{
        "id": 1,
        "created_at": "2026-12-01",
        "customer": "Ana",
        "subject": "Acceso",
        "category": "Acceso a la cuenta",
        "priority": "Alta",
        "status": "En proceso",
        "summary": "No ingresa"
    }])

    assert b"id,created_at,customer" in data
