from aiogram.types import Message
from loader import router
from aiogram import F


@router.message(F.text == 'Шутка')
async def fun_text(message: Message):
    await message.answer(text='1+1=11')

@router.message(F.text == 'Играем!')
async def game_text(message: Message):
    dice_mess = await message.answer_dice(emoji='🎲')
    value_dice = dice_mess.dice.value
    if value_dice<5:
        await message.answer(text='К сожалению, ты проиграл!')
    else:
        await message.answer(text=f'Твой выигрыш составил {value_dice}!')


