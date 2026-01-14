import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

from config import BOT_TOKEN, WHITELIST_USER_IDS


from filters import BAD_WORDS

from datetime import datetime, timedelta
from aiogram.types import ChatPermissions


async def on_message(message: Message):
    # Игнор сообщений от ботов
    if message.from_user.is_bot:
        return

    user_id = message.from_user.id
    username = message.from_user.username
    text = message.text.lower()

    # Игнор whitelist
    if user_id in WHITELIST_USER_IDS:
        print(f"[WHITELIST] сообщение от {username} ({user_id}) — игнор")
        return

        # Разбиваем текст на слова и нормализуем
    words = [
        word.strip(string.punctuation)
        for word in text.split()
    ]

    for word in words:
        if not word:
            continue

        if word in BAD_WORDS:
            # 1. Удаляем сообщение
            try:
                await message.delete()
                print(
                    f"[DELETED] '{word}' "
                    f"от {username} ({user_id})"
                )
            except Exception as e:
                print(
                    f"[ERROR] не удалось удалить сообщение "
                    f"от {username} ({user_id}): {e}"
                )
                return

            # 2. Ограничиваем пользователя на 1 час
            until_time = datetime.now() + timedelta(hours=1)

            try:
                await message.chat.restrict(
                    user_id=user_id,
                    permissions=ChatPermissions(can_send_messages=False),
                    until_date=until_time
                )
                print(
                    f"[MUTED] {username} ({user_id}) до {until_time}"
                )
            except Exception as e:
                print(
                    f"[ERROR] не удалось замьютить "
                    f"{username} ({user_id}): {e}"
                )
                return

            # 3. Уведомление в чат
            try:
                await message.answer(
                    f"🚫 Пользователь @{username}\n"
                    f"Сообщение удалено за использование запрещённой лексики.\n"
                    f"⏳ Ограничение на отправку сообщений: 1 час."
                )
            except Exception as e:
                print(
                    f"[ERROR] не удалось отправить уведомление: {e}"
                )

            return




    # Обычное сообщение
    print(
        f"[MSG] от {username} ({user_id}) "
        f"в чате {message.chat.id}: {message.text}"
    )



async def main():
    logging.basicConfig(level=logging.INFO)

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Регистрируем обработчик текстовых сообщений
    dp.message.register(on_message, F.text)

    print("Бот запущен и слушает сообщения")

    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен вручную")
