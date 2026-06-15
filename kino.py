import logging
import sys
from aiogram.types import FSInputFile



from aiogram import Bot, Dispatcher, F,html
from aiogram.types import Message, InlineKeyboardMarkup,InlineKeyboardButton,CallbackQuery,ReplyKeyboardMarkup,KeyboardButton
from aiogram.filters import CommandStart,Command
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
import asyncio


TOKEN = "8602839923:AAECkqC2uyQnGBMgf9EQLM5hTiWTy6xYW2s"
bot = Bot(token= TOKEN)
dp = Dispatcher()



cartoon = [{"nomi": "Frozen",
            "video" : "frozen1.mp4",
            "photo": "https://m.media-amazon.com/images/I/819tMCBbX8L._AC_UF1000,1000_QL80_.jpg"},
            {"nomi": "Frozen 2",
             "video" : "frozen2",
            "photo": "https://m.media-amazon.com/images/I/819tMCBbX8L._AC_UF1000,1000_QL80_.jpg"}]

horror = [{
            "id": "1",
            "nomi": "NUN",
            "photo": "https://m.media-amazon.com/images/I/819tMCBbX8L._AC_UF1000,1000_QL80_.jpg",
            "video": "video.mp4"
        }]


menu_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text ="Cartoon"),KeyboardButton(text ="Horror")],
        [KeyboardButton(text="Comedy"), KeyboardButton(text="Detiktiv")]
    ],
    resize_keyboard=True
)

@dp.message(CommandStart())
async def start_handler(message:Message):
    await message.answer("xush kelisbsiz",reply_markup=menu_keyboard)



@dp.message(F.text == "Cartoon")
async def cartoo(messase: Message):
    for i in range(len(cartoon)):
         caption = f"Kino nomi: {cartoon[i].get("nomi")}"
         watch_keyboard = InlineKeyboardMarkup(
                inline_keyboard=[
                 [InlineKeyboardButton(text="Kinoni ko'rish", callback_data=f"show_carton_{cartoon[i].get("nomi")}")]
            ])
         await messase.answer_photo(photo=cartoon[i].get("photo"),caption=caption,reply_markup=watch_keyboard)


@dp.callback_query(F.data.startswith("show_carton_"))
async def watch_movie(callback: CallbackQuery):

    kinoni_nomi= callback.data.split("_")[1]

    for x in cartoon:
        if x.get("nomi") == kinoni_nomi:
            await callback.message.answer_video(
                video=FSInputFile(x.get("video")),
                caption=x.get("title")
            )
            break


   




async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)



if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())