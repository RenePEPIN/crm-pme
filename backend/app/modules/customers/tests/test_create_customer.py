"""Tests TDD - Sprint 1 - Comportement 1: créer un client valide."""

from importlib import import_module


def _load_create_customer():
    try:
        module = import_module("app.modules.customers.service")
    except ModuleNotFoundError as exc:
        raise AssertionError(
            "Module attendu manquant: app.modules.customers.service"
        ) from exc

    create_customer = getattr(module, "create_customer", None)
    assert callable(create_customer), "Fonction attendue manquante: create_customer"
    return create_customer


def test_create_customer_with_valid_email_returns_customer_payload():
    # Pourquoi maintenant: ce comportement ouvre le premier chemin nominal du CRM.
    # Ce qu'il débloque ensuite: validations négatives, doublons, consultation et API.
    # Ce qu'il protège: le contrat minimal du module customers.
    # Sans lui: impossible de distinguer absence de socle et vraie régression métier.
    create_customer = _load_create_customer()

    payload = {
        "name": "Acme PME",
        "email": "contact@acme.fr",
    }

    created = create_customer(payload)

    assert isinstance(created, dict)
    assert created["name"] == "Acme PME"
    assert created["email"] == "contact@acme.fr"