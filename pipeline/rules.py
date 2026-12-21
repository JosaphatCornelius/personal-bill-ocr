from __future__ import annotations

from pipeline.models import DocumentType

KEYPHRASES: dict[DocumentType, tuple[str, ...]] = {
    DocumentType.QR_RECEIPT: (
        "qris pay", "customer copy", "merchant copy", "invoice number",
        "trace number", "batch number", "incl.tax", "acquirer",
        "customer pan", "nama customer",
    ),
    DocumentType.BANK_TRANSFER: (
        "money successfully sent", "transfer successful", "transfer started",
        "request submitted to bank", "share receipt", "see details",
    ),
    DocumentType.IN_APP_PURCHASE: (
        "pembayaran berhasil", "detail transaksi", "id pembayaran",
        "metode pembayaran", "segera aktif", "jumlah pembayaran",
    ),
}


def classify(lines: list[dict]) -> tuple[DocumentType, float]:
    text = " ".join(l["text"].lower() for l in lines)
    scores: dict[DocumentType, float] = {}
    for dtype, phrases in KEYPHRASES.items():
        hits = sum(1 for p in phrases if p in text)
        scores[dtype] = hits / len(phrases)
    best = max(scores, key=scores.get)
    if scores[best] == 0.0:
        return DocumentType.UNKNOWN, 0.0
    return best, scores[best]
