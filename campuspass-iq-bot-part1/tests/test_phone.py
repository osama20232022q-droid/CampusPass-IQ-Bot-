from app.utils.phone import is_valid_iraqi_mobile, normalize_iraqi_phone


def test_normalize_iraqi_phone_from_international_format() -> None:
    assert normalize_iraqi_phone("+964 770 123 4567") == "07701234567"


def test_validate_iraqi_mobile() -> None:
    assert is_valid_iraqi_mobile("07701234567") is True
    assert is_valid_iraqi_mobile("12345") is False
    assert is_valid_iraqi_mobile("07101234567") is False
