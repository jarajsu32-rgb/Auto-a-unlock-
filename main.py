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

SHARE_URL = "https://t.me/share/url?url=&text=𝗝𝗼𝗶𝗻%20𝗙𝗮𝘀𝘁👇🏻%0Ahttps://t.me/%2BVHw97vd-uRxjZGM5"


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
    await asyncio.sleep(60)
    txt = (
        f"{username} 𝗡𝗢 𝗔𝗖𝗖𝗘𝗦𝗦 𝗖𝗛𝗔𝗡𝗘𝗟𝗟!\n\n"
        "𝗬𝗢𝗨 𝗖𝗔𝗡 𝗙𝗜𝗫 𝗜𝗧 😏\n\n"
        "𝗦𝗛𝗔𝗥𝗘 𝗧𝗢 𝟮 𝗚𝗥𝗢𝗨𝗣 𝗧𝗢 𝗢𝗣𝗘𝗡\n"
        "-- 𝟬/𝟮 ( 𝟲𝟭.𝟲𝟲𝟯 + 𝗩𝗜𝗗 ) --"
    )
    try:
        v_list = await c.send_media_group(user_id, [InputMediaVideo(V3), InputMediaVideo(V4)])
        asyncio.create_task(auto_delete(v_list, 60))
        await c.send_message(user_id, txt, reply_markup=get_keyboard())
    except Exception:
        pass


# --- HANDLERS ---
@app.on_chat_join_request()
async def join_handler(c, r: ChatJoinRequest):
    user = r.from_user
    username = f"@{user.username}" if user.username else user.first_name
    asyncio.create_task(auto_approve_request(c, r))

    txt = (
        f"{username} 𝗡𝗢 𝗔𝗖𝗖𝗘𝗦𝗦 𝗖𝗛𝗔𝗡𝗘𝗟𝗟!\n\n"
        "𝗬𝗢𝗨 𝗖𝗔𝗡 𝗙𝗜𝗫 𝗜𝗧 😏\n\n"
        "𝗦𝗛𝗔𝗥𝗘 𝗧𝗢 𝟮 𝗚𝗥𝗢𝗨𝗣 𝗧𝗢 𝗢𝗣𝗘𝗡\n"
        "-- 𝟬/𝟮 ( 𝟲𝟭.𝟲𝟲𝟯 + 𝗩𝗜𝗗 ) --"
    )
    try:
        v_list = await c.send_media_group(user.id, [InputMediaVideo(V1), InputMediaVideo(V2)])
        t_msg = await c.send_message(user.id, txt, reply_markup=get_keyboard())
        asyncio.create_task(auto_delete(v_list + [t_msg], 60))
    except Exception:
        pass
    asyncio.create_task(send_delayed_content(c, user.id, username))


@app.on_callback_query(filters.regex("^instant_access$"))
async def instant_access_cb(c, cb: CallbackQuery):
    await cb.answer("complete the share to unlock the group🤖", show_alert=True)


@app.on_message(filters.command("start") & filters.private)
async def start_cmd(c, m):
    await m.reply_text("Welcome 🙏🏻")


# --- MAIN ASYNC RUNNER ---
async def main():
    threading.Thread(target=run_health_check, daemon=True).start()
    await app.start()
    print("🤖 Bot started successfully with Render Fix!")

    await idle()
    await app.stop()


if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(main())
