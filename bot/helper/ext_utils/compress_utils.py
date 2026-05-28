# This file is a part of hemanth-WZML (github.com/hemanth/hemanth-WZML)

import asyncio
from asyncio import create_subprocess_exec, sleep
from asyncio.subprocess import PIPE
from os import path as ospath, walk
from aiofiles.os import remove, path as aiopath, makedirs
from bot import LOGGER, cpu_eater_lock, bot_cache
from bot.core.config_manager import BinConfig
from bot.helper.ext_utils.bot_utils import sync_to_async
from bot.helper.ext_utils.media_utils import FFMpeg, get_document_type, get_media_info
from bot.helper.telegram_helper.button_build import ButtonMaker
from bot.helper.telegram_helper.message_utils import send_message, delete_message, edit_message
from pyrogram.filters import regex
from pyrogram.handlers import CallbackQueryHandler
from bot.core.tg_client import TgClient
from time import time

COMPRESS_QUALITIES = {
    "144p": "scale=-2:144",
    "240p": "scale=-2:240",
    "360p": "scale=-2:360",
    "480p": "scale=-2:480",
    "720p": "scale=-2:720",
    "1080p": "scale=-2:1080",
    "2160p": "scale=-2:2160",
    "4k": "scale=-2:2160",
}

class CompressVideo:
    def __init__(self, listener):
        self._listener = listener
        self.ffmpeg = FFMpeg(listener)

    async def compress(self, dl_path, gid, quality):
        if quality not in COMPRESS_QUALITIES and quality != "OG":
            quality = await self._ask_quality()

        is_file = await aiopath.isfile(dl_path)
        files = []
        if is_file:
            is_video, _, _ = await get_document_type(dl_path)
            if is_video:
                files.append(dl_path)
        else:
            for dirpath, _, filenames in await sync_to_async(walk, dl_path):
                for file_ in filenames:
                    f_path = ospath.join(dirpath, file_)
                    is_video, _, _ = await get_document_type(f_path)
                    if is_video:
                        files.append(f_path)

        if not files:
            return dl_path

        for f_path in files:
            if self._listener.is_cancelled:
                break

            self._listener.subname = ospath.basename(f_path)
            media_info = await get_media_info(f_path)
            if media_info:
                self.ffmpeg._total_time = media_info[0]

            ext = ospath.splitext(f_path)[1]
            output_path = f"{ospath.splitext(f_path)[0]}_compressed{ext}"

            cmd = [
                BinConfig.FFMPEG_NAME, "-hide_banner", "-loglevel", "error",
                "-progress", "pipe:1", "-i", f_path,
                "-c:v", "libx265", "-crf", "26", "-preset", "slow",
            ]

            if quality != "OG":
                cmd.extend(["-vf", COMPRESS_QUALITIES[quality]])

            cmd.extend([
                "-c:a", "aac", "-b:a", "128k",
                "-c:s", "copy",
                "-map", "0",
                output_path
            ])

            self.ffmpeg.clear()
            self._listener.subproc = await create_subprocess_exec(
                *cmd, stdout=PIPE, stderr=PIPE
            )

            await self.ffmpeg._ffmpeg_progress()
            _, stderr = await self.ffmpeg.subproc.communicate()
            code = self.ffmpeg.subproc.returncode

            if code == 0:
                await remove(f_path)
                await sync_to_async(ospath.rename, output_path, f_path)
            else:
                stderr = stderr.decode().strip() if stderr else "Unknown error"
                LOGGER.error(f"Compression failed for {f_path}: {stderr}")
                if await aiopath.exists(output_path):
                    await remove(output_path)

        return dl_path

    async def _ask_quality(self):
        user_id = self._listener.user_id
        msg_id = self._listener.mid
        buttons = ButtonMaker()
        qualities = ["144p", "240p", "360p", "480p", "720p", "1080p", "2160p", "4k"]
        for q in qualities:
            buttons.data_button(q, f"compq {user_id} {msg_id} {q}")

        buttons.data_button("Original", f"compq {user_id} {msg_id} OG")
        buttons.data_button("Cancel", f"compq {user_id} {msg_id} cancel", "footer")

        prompt = await send_message(
            self._listener.message,
            "<b>Select Compression Quality:</b>",
            buttons.build_menu(3),
        )

        start_time = time()
        bot_cache[msg_id] = [None, False, False, start_time]

        try:
            while time() - start_time <= 60:
                await sleep(1)
                entry = bot_cache.get(msg_id)
                if entry is None or entry[1] or entry[2]:
                    break

            entry = bot_cache.get(msg_id, [None, False, True, start_time])
            quality, is_done, is_cancelled, _ = entry

            await delete_message(prompt)

            if is_cancelled or not is_done:
                return "OG"
            return quality
        finally:
            bot_cache.pop(msg_id, None)

async def compress_callback(_, query):
    user_id = query.from_user.id
    data = query.data.split()

    if user_id != int(data[1]):
        return await query.answer("Not Yours!", show_alert=True)

    msg_id = int(data[2])
    if msg_id not in bot_cache:
        return await query.answer("Session expired!", show_alert=True)

    action = data[3]
    if action == "cancel":
        bot_cache[msg_id][2] = True
        await query.answer("Cancelled!")
    else:
        bot_cache[msg_id][0] = action
        bot_cache[msg_id][1] = True
        await query.answer(f"Selected {action}")

TgClient.bot.add_handler(
    CallbackQueryHandler(compress_callback, filters=regex(r"^compq"))
)
