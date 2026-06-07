from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
import asyncio
import os

TOKEN = os.getenv("TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID"))

bot = Bot(
    token=TOKEN,
    default=DefaultBotProperties(
        parse_mode=ParseMode.HTML
    )
)

dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: types.Message):

    me = await bot.get_me()

    link = f"https://t.me/{me.username}"

    await message.answer(
        f"""
📩 Анонимные сообщения

Отправь:
— текст
— фото
— видео

Ссылка:
{link}
"""
    )


@dp.message()
async def anon(message: types.Message):

    if message.from_user.id == OWNER_ID:
        return

    text = "📩 Новое анонимное сообщение\n"

    if message.text:

        await bot.send_message(
            OWNER_ID,
            text + f"\n💬 {message.text}"
        )

    elif message.photo:

        photo = message.photo[-1].file_id

        caption = text

        if message.caption:
            caption += f"\n💬 {message.caption}"

        await bot.send_photo(
            OWNER_ID,
            photo,
            caption=caption
        )

    elif message.video:

        video = message.video.file_id

        caption = text

        if message.caption:
            caption += f"\n💬 {message.caption}"

        await bot.send_video(
            OWNER_ID,
            video,
            caption=caption
        )

    await message.answer("✅ Отправлено анонимно")


async def main():
    print("BOT STARTED")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())