import asyncio
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pyrogram import Client, filters, idle
from pyrogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    ChatJoinRequest,
    InputMediaVideo,
    CallbackQuery,
)

# --- RENDER PORT FIX ---
class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is Running")

    def log_message(self, format, *args):
        return


def run_health_check():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthCheckHandler)
    print(f"ℹ️ Health check server started on port {port}")
    server.serve_forever()


# --- CONFIGURATION ---
API_ID = 34962054
API_HASH = "58ce8b43dcfb293afe2ea2fc7add8f5c"
BOT_TOKEN = "8951403439:AAEBQOF4mO0hxSZJ6qweHCGtycLC0YII4bc"
BOT_USERNAME = "Heaven27327bot"

# --- UPDATED FILE IDs ---
V1 = "BAACAgUAAxkBAAMCasQX204yGWByts19hblRZVsIi38AAoAfAAIXmglW8kRrkueoSAceBA"
V2 = "BAACAgUAAxkBAAMEasQX5oIks8-QgFPfYfcsJtQ47PsAAoUfAAIXmglW63AGvub06yoeBA"
V3 = "BAACAgUAAxkBAAMIasQX-bgd1kvxsMALDkZg8pMtlPoAAoYfAAIXmglWlJDPqHzkikYeBA"
V4 = "BAACAgUAAxkBAAMGasQX8MA90VxdBbhpbvjxQfog8_AAAocfAAIXmglWybRzyCAYINYeBA"

P1 = "AgACAgUAAxkBAAMMasQY1nPzG10R-dI1NsaxYcWCMv4AAnoPaxsXmglW1AUfkBc7r-cACAEAAwIAA3kABx4E"

app = Client("my_bot2", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

SHARE_URL = "https://t.me/share/url?url=https://t.me/%2BycNVwy4dNGNjNjBh"


def get_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("𝗦𝗛𝗔𝗥𝗘 - 𝟬/𝟮", url=SHARE_URL)],
        [InlineKeyboardButton("𝗛𝗘𝗥𝗘 - 𝗶𝗻𝘀𝘁𝗮𝗻𝘁 𝗮𝗰𝗰𝗲𝘀𝘀", callback_data="instant_access")],
    ])


# --- FUNCTIONS ---
async def auto_delete(msgs, delay):
    await asyncio.sleep(delay)
    for m in msgs:
        try:
            await m.delete()
            await asyncio.sleep(0.5)
        except Exception:
            pass


async def auto_approve_request(c, r: ChatJoinRequest):
    await asyncio.sleep(900)
    try:
        await c.approve_chat_join_request(r.chat.id, r.from_user.id)
        print(f"✅ Approved user: {r.from_user.id}")
    except Exception:
        pass


async def send_delayed_content(c, user_id, username):
    await asyncio.sleep(
