from src.extractors.entity_extractor import extract_entities


def test_extract_basic_entities():
    text = (
        "Заявление от Иванов Иван Иванович от 12.02.2026, "
        "ИИН 900101300111, email test@mail.kz, тел +77001234567, № AB-33"
    )
    entities = extract_entities(text)
    assert entities["fio"] == "Иванов Иван Иванович"
    assert entities["date"] == "12.02.2026"
    assert entities["iin_bin"] == "900101300111"
    assert entities["email"] == "test@mail.kz"
