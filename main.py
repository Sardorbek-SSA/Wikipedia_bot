from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram .filters import CommandStart,Command
import asyncio
from environs import Env
import wikipedia

env = Env()
env.read_env()

TOKEN = env.str("BOT_TOKEN")

dp = Dispatcher()
wikipedia.set_lang("en")

@dp.message(CommandStart())
async def start(message:Message):
    await message.answer("Hi! Send me any topic, and I'll find information from Wikipedia")
    
@dp.message()
async def get_info(message: Message):
    query = message.text
    try:
        page = wikipedia.page(query)
        summary = wikipedia.summary(query, sentences=2)
        await message.answer(f"📖{summary}\n\n🔗 {page.url}")
    except wikipedia.exceptions.DisambiguationError as e:
        await message.answer("This topic has multiple meanings, please be more specific.\n\nExamples:\n"+"\n".join(e.options[:5]))
    except wikipedia.exceptions.PageError:
        await message.answer("Sorry, I couldn't find anything about that")
    except Exception as ex:
        await message.answer(f"⚠️Error: {ex}")
        
async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)
    


    
if __name__ == "__main__":
    asyncio.run(main())