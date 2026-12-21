# tests/test_rules.py
from pipeline.models import DocumentType
from pipeline.rules import classify
from tests.fixtures import QR_RECEIPT_LINES, BANK_TRANSFER_LINES, IN_APP_LINES


def test_classify_qr_receipt():
    dtype, conf = classify(QR_RECEIPT_LINES)
    assert dtype is DocumentType.QR_RECEIPT
    assert conf > 0.5


def test_classify_bank_transfer():
    dtype, _ = classify(BANK_TRANSFER_LINES)
    assert dtype is DocumentType.BANK_TRANSFER


def test_classify_in_app_purchase():
    dtype, _ = classify(IN_APP_LINES)
    assert dtype is DocumentType.IN_APP_PURCHASE


def test_classify_unknown():
    dtype, conf = classify([{"text": "gibberish with no known phrases", "confidence": 1.0}])
    assert dtype is DocumentType.UNKNOWN
    assert conf == 0.0
