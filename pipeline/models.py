from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class DocumentType(str, Enum):
    QR_RECEIPT = "qr_receipt"
    BANK_TRANSFER = "bank_transfer"
    IN_APP_PURCHASE = "in_app_purchase"
    UNKNOWN = "unknown"


@dataclass
class Transaction:
    # Firefly III transaction fields (these get posted)
    type: str = "withdrawal"            # withdrawal|deposit|transfer|...
    date: str | None = None             # "YYYY-MM-DD"
    amount: str | None = None           # "30000.00" (Firefly uses strings)
    description: str | None = None
    source_name: str | None = None      # asset account; None -> Firefly default
    destination_name: str | None = None # expense account (merchant)
    category_name: str | None = None
    currency_code: str = "IDR"
    tags: list[str] = field(default_factory=list)
    notes: str | None = None
    external_id: str | None = None      # original filename (dedup key)

    # provenance (NOT serialized into the payload)
    document_type: DocumentType = DocumentType.UNKNOWN
    confidence: float = 0.0
    source: str = "rule"

    def to_payload(self) -> dict:
        body = {
            "type": self.type,
            "date": self.date,
            "amount": self.amount,
            "description": self.description,
            "destination_name": self.destination_name,
            "category_name": self.category_name,
            "currency_code": self.currency_code,
            "external_id": self.external_id,
        }
        if self.source_name:
            body["source_name"] = self.source_name
        if self.tags:
            body["tags"] = self.tags
        if self.notes:
            body["notes"] = self.notes
        return {"transactions": [body]}
