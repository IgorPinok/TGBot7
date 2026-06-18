import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import WebAppInfo

# 1. Создаем объект бота, передавая токен в класс Bot
bot = Bot(token='8991325756:AAG9OqTvs0afpdhSV0evAMsVVCq565v9yaY')

# 2. Инициализируем диспетчер (в v3 бот внутрь Dispatcher не передается)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: types.Message):  # Исправлено: types (во множественном числе)
    markup = types.ReplyKeyboardMarkup(
        keyboard=[
            [types.KeyboardButton(text='open website', web_app=WebAppInfo(url='https://github.com/IgorPinok/html.git'))]
        ],
        resize_keyboard=True
    )
    await message.answer('Hello my friend', reply_markup=markup)

# 3. Создаем главную функцию для асинхронного запуска
async def main():
    # Очищаем подвисшие сообщения и запускаем опрос сервера
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == '__main__':
    # Запускаем асинхронный цикл
    asyncio.run(main())