from aiogram.fsm.state import State, StatesGroup

class ComplaintState(StatesGroup):
    waiting_url = State()
    waiting_reason = State()
    waiting_comment = State()