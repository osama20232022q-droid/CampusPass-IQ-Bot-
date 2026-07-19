from aiogram.fsm.state import State, StatesGroup


class RegistrationStates(StatesGroup):
    full_name = State()
    phone = State()
    governorate = State()
    university = State()
    college = State()
    department = State()
    stage = State()


class SupportStates(StatesGroup):
    waiting_message = State()
