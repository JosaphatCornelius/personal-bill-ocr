# tests/test_models.py
from pipeline.models import DocumentType, Transaction


def test_transaction_to_payload_is_firefly_shape():
    t = Transaction(
        type="withdrawal", date="2026-12-04", amount="30000.00",
        description="GRAND PARAGON XXI-DELUXE",
        destination_name="GRAND PARAGON XXI-DELUXE",
        category_name="entertainment", external_id="IMG20261204184311.jpg",
    )
    p = t.to_payload()
    assert list(p.keys()) == ["transactions"]
    tx = p["transactions"][0]
    assert tx["type"] == "withdrawal"
    assert tx["amount"] == "30000.00"
    assert tx["destination_name"] == "GRAND PARAGON XXI-DELUXE"
    assert tx["category_name"] == "entertainment"
    assert tx["external_id"] == "IMG20261204184311.jpg"
    # provenance fields must NOT leak into the posted payload
    assert "document_type" not in tx
    assert "confidence" not in tx
    assert "source" not in tx


def test_defaults():
    t = Transaction()
    assert t.currency_code == "IDR"
    assert t.source == "rule"
    assert t.document_type is DocumentType.UNKNOWN
