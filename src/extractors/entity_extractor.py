from typing import Dict, Optional

from src.utils.patterns import (
    ADDRESS_RE,
    AMOUNT_KEYWORD_RE,
    AMOUNT_RE,
    DATE_RE,
    DOC_NUMBER_RE,
    EMAIL_RE,
    FIO_LABELED_RE,
    FIO_RE,
    IIN_BIN_RE,
    PHONE_RE,
)


def _first_or_none(match) -> Optional[str]:
    if not match:
        return None
    if isinstance(match, tuple):
        return match[0]
    return match


def extract_entities(text: str) -> Dict[str, Optional[str]]:
    text = text or ""
    labeled_fio = FIO_LABELED_RE.findall(text)
    fio_candidates = labeled_fio if labeled_fio else FIO_RE.findall(text)
    fio = _first_or_none(fio_candidates[0]) if fio_candidates else None

    date_candidates = DATE_RE.findall(text)
    date = _first_or_none(date_candidates[0]) if date_candidates else None

    doc_number_candidates = DOC_NUMBER_RE.findall(text)
    doc_number = _first_or_none(doc_number_candidates[0]) if doc_number_candidates else None

    amount_keyword = AMOUNT_KEYWORD_RE.findall(text)
    if amount_keyword:
        amount = _first_or_none(amount_keyword[0])
    else:
        all_amounts = [item for item in AMOUNT_RE.findall(text) if len(item.replace(" ", "")) >= 4]
        amount = _first_or_none(all_amounts[0]) if all_amounts else None

    iin_bin = _first_or_none(IIN_BIN_RE.findall(text)[0]) if IIN_BIN_RE.findall(text) else None
    address = _first_or_none(ADDRESS_RE.findall(text)[0]) if ADDRESS_RE.findall(text) else None
    phone = _first_or_none(PHONE_RE.findall(text)[0]) if PHONE_RE.findall(text) else None
    email = _first_or_none(EMAIL_RE.findall(text)[0]) if EMAIL_RE.findall(text) else None
    return {
        "fio": fio,
        "date": date,
        "doc_number": doc_number,
        "amount": amount.replace(" ", "") if amount else None,
        "iin_bin": iin_bin,
        "address": address,
        "phone": phone,
        "email": email,
    }
