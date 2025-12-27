import os
import re
import urllib.parse
import asyncio
import yt_dlp
import requests
from aiogram import Bot, Dispatcher, types, F, html
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, FSInputFile
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.storage.memory import MemoryStorage


TELEGRAM_TOKEN = "8414695242:AAFVxnNLlAQzTt_M1N2eEYqc8BfMgiZEWZw"
YT_API_KEY = "AIzaSyDTN5NH1sXUrCL5U8foyxH8srpC78gExY8"
MUSIC_PER_PAGE = 5

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher(storage=MemoryStorage())


def sanitize_filename(title: str) -> str:
    return re.sub(r'[\\/*?:"<>|]', "", title)

def search_youtube(query: str, page_token: str = None):
    url = (
        f"https://www.googleapis.com/youtube/v3/search"
        f"?part=snippet&q={urllib.parse.quote(query)}"
        f"&type=video&maxResults={MUSIC_PER_PAGE}&key={YT_API_KEY}"
    )
    if page_token:
        url += f"&pageToken={page_token}"

    try:
        r = requests.get(url, timeout=10)
        return r.json() if r.status_code == 200 else None
    except Exception as e:
        print(f"❌ YouTube search failed: {e}")
        return None

def download_audio(video_url: str, save_path: str, video_title: str):
    safe_title = sanitize_filename(video_title)
    os.makedirs(save_path, exist_ok=True)
    opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(save_path, f"{safe_title}.%(ext)s"),
        "quiet": True,
    }
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(video_url, download=True)
            return ydl.prepare_filename(info)
    except Exception as e:
        print(f"❌ Download failed: {e}")
        return None

def build_keyboard(results, query, prev_token=None, next_token=None):
    builder = InlineKeyboardBuilder()
    for i, item in enumerate(results, start=1):
        title = item["snippet"]["title"]
        video_id = item["id"]["videoId"]
        builder.button(text=str(i), callback_data=f"play:{video_id}")
    builder.adjust(5)

    nav = []
    if prev_token:
        nav.append(InlineKeyboardButton(
            text="⬅️ Prev",
            callback_data=f"page:prev:{urllib.parse.quote(query)}:{prev_token}"
        ))
    if next_token:
        nav.append(InlineKeyboardButton(
            text="Next ➡️",
            callback_data=f"page:next:{urllib.parse.quote(query)}:{next_token}"
        ))
    if nav:
        builder.row(*nav)
    return builder.as_markup()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("🎵 Hello! Send me a song name or an artist, and I’ll show you a list of results.")

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    text = (
        "🎧 *Music Finder Bot*\n\n"
        "Discover and download any song or artist directly from YouTube.\n\n"
        "💡 *How to use:*\n"
        "1. Type the *name of a song* or an *artist*.\n"
        "2. Choose the matching result from the list.\n"
        "3. Wait a few seconds — your audio file will be sent automatically!\n\n"
        "📥 *Features:*\n"
        "- Fast YouTube search\n"
        "- High-quality audio download\n"
        "- Easy navigation between result pages"
    )
    await message.answer(text, parse_mode=ParseMode.MARKDOWN)

@dp.message(Command("contact"))
async def cmd_contact(message: types.Message):
    text = (
        "📩 *Contact the Developer*\n\n"
        "If you find any *bugs*, have *issues*, or want to *share ideas*, feel free to reach out!\n\n"
        "💬 Your feedback really helps improve the bot."
        "Developers nickname: @ninikets"
    )
    await message.answer(text, parse_mode=ParseMode.MARKDOWN)

@dp.message(F.text & ~F.text.startswith("/"))
async def search_music(message: types.Message, state):
    query = message.text.strip()
    data = search_youtube(query)

    if not data or "items" not in data:
        await message.answer("❌ Nothing found, try again.")
        return

    await state.update_data(query=query, results=data)
    results = data["items"]

    text = "🎶 Search results:\n\n" + "\n".join(
        f"{i+1}. {html.quote(v['snippet']['title'])}" for i, v in enumerate(results)
    )

    markup = build_keyboard(results, query, data.get("prevPageToken"), data.get("nextPageToken"))
    await message.answer(text, reply_markup=markup, parse_mode=ParseMode.HTML)

@dp.callback_query(F.data.startswith("page:"))
async def paginate(callback: types.CallbackQuery, state):
    _, direction, query_enc, token = callback.data.split(":", 3)
    query = urllib.parse.unquote(query_enc)
    data = search_youtube(query, page_token=token)

    if not data or "items" not in data:
        await callback.answer("⚠️ Couldn’t load more results.")
        return

    await state.update_data(query=query, results=data)
    results = data["items"]

    text = "🎶 Search results:\n\n" + "\n".join(
        f"{i+1}. {html.quote(v['snippet']['title'])}" for i, v in enumerate(results)
    )

    markup = build_keyboard(results, query, data.get("prevPageToken"), data.get("nextPageToken"))
    await callback.message.edit_text(text, reply_markup=markup, parse_mode=ParseMode.HTML)

@dp.callback_query(F.data.startswith("play:"))
async def play_audio(callback: types.CallbackQuery, state):
    video_id = callback.data.split(":")[1]
    video_url = f"https://www.youtube.com/watch?v={video_id}"
    await callback.message.edit_text("⏬ Downloading audio... please wait.")

    user_data = await state.get_data()
    items = user_data.get("results", {}).get("items", [])
    title = next((i["snippet"]["title"] for i in items if i["id"]["videoId"] == video_id), "Unknown")

    file = download_audio(video_url, "downloads", title)
    if not file or not os.path.exists(file):
        await callback.message.answer("❌ Failed to download this track. Check console for errors.")
        return

    await callback.message.answer_audio(audio=FSInputFile(file), title=title)
    os.remove(file)

if __name__ == "__main__":
    print("🎧 Bot running...")
    asyncio.run(dp.start_polling(bot))
