from aiogram import Bot, Router
from aiogram.filters import Command
from aiogram.types import Message

from config import USER_ID
import services.file_read as f

router = Router()


@router.message(Command('start'))
async def get_user_id(message: Message):
    await message.answer('pr')


@router.message()
async def show_message(message: Message):
    if message.from_user.id == USER_ID:
        answer = message.text
        print(f"ОТВЕТ:{answer}")
        f.save_answer(answer)
    else:
        await message.answer("ти ктьо")


@router.message(Command('test'))
async def asdasd(message: Message):
    await message.answer('pr')


async def send_question(bot: Bot):
    quesiton = f.get_question()
    await bot.send_message(USER_ID, text=quesiton)
