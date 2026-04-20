import re


EMAIL_RE = re.compile(r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b")
PHONE_RE = re.compile(r"(?:\+?\d[\d\-\s()]{8,}\d)")
DATE_RE = re.compile(r"\b(\d{1,2}[./-]\d{1,2}[./-]\d{2,4})\b")
DOC_NUMBER_RE = re.compile(r"(?:№|N|No\.?)\s*([A-Za-zА-Яа-я0-9\-\/]+)")
AMOUNT_RE = re.compile(r"\b(\d[\d\s]{0,12}(?:[.,]\d{1,2})?)\s*(?:₸|тенге|kzt|руб|₽|usd|\$)?\b", re.IGNORECASE)
AMOUNT_KEYWORD_RE = re.compile(
    r"(?:итого|сумма|к оплате|оплатить|total)\s*[:\-]?\s*(\d[\d\s]{0,12}(?:[.,]\d{1,2})?)",
    re.IGNORECASE,
)
IIN_BIN_RE = re.compile(r"\b\d{12}\b")
ADDRESS_RE = re.compile(
    r"\b(?:г\.?|город|ул\.?|улица|пр\.?|проспект|д\.?|дом|кв\.?|микрорайон)\s+[А-Яа-яA-Za-z0-9\s\-.,]+",
    re.IGNORECASE,
)
FIO_RE = re.compile(r"\b[А-ЯЁ][а-яё]+ [А-ЯЁ][а-яё]+(?: [А-ЯЁ][а-яё]+)?\b")
FIO_LABELED_RE = re.compile(
    r"(?:фио|ф\.?и\.?о\.?|заявитель|контактное лицо)\s*[:\-]?\s*([А-ЯЁ][а-яё]+ [А-ЯЁ][а-яё]+(?: [А-ЯЁ][а-яё]+)?)",
    re.IGNORECASE,
)
