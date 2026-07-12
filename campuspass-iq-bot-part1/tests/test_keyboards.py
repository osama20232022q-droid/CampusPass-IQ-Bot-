from app.core.constants import Buttons
from app.keyboards.reply import main_menu_keyboard


def test_regular_user_does_not_see_admin_button() -> None:
    keyboard = main_menu_keyboard(is_admin=False)
    labels = {button.text for row in keyboard.keyboard for button in row}
    assert Buttons.ADMIN not in labels


def test_admin_sees_admin_button() -> None:
    keyboard = main_menu_keyboard(is_admin=True)
    labels = {button.text for row in keyboard.keyboard for button in row}
    assert Buttons.ADMIN in labels


def test_main_menu_never_requests_phone_contact() -> None:
    keyboard = main_menu_keyboard(is_admin=True)
    assert all(
        button.request_contact is not True
        for row in keyboard.keyboard
        for button in row
    )
