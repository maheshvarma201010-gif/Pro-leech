# This file is a part of hemanth-WZML (github.com/hemanth/hemanth-WZML)

import asyncio
from asyncio import create_subprocess_exec, sleep
from asyncio.subprocess import PIPE
from os import path as ospath, walk
from aiofiles.os import remove, path as aiopath
from bot import LOGGER, bot_cache, task_dict, task_dict_lock
from bot.core.config_manager import BinConfig
from bot.helper.ext_utils.bot_utils import sync_to_async
from bot.helper.ext_utils.media_utils import get_streams, FFMpeg, get_document_type
from bot.helper.telegram_helper.button_build import ButtonMaker
from bot.helper.telegram_helper.message_utils import send_message, edit_message, delete_message
from pyrogram.filters import regex
from pyrogram.handlers import CallbackQueryHandler
from bot.core.tg_client import TgClient
from time import time

class RmStream:
    def __init__(self, listener):
        self._listener = listener
        self.ffmpeg = FFMpeg(listener)

    async def rmstream(self, dl_path, gid):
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

            streams = await get_streams(f_path)
            if not streams:
                continue

            audio_streams = [s for s in streams if s['codec_type'] == 'audio']
            subtitle_streams = [s for s in streams if s['codec_type'] == 'subtitle']

            if not audio_streams and not subtitle_streams:
                continue

            # interactive stream selection
            selected_streams = await self._select_streams(f_path, audio_streams, subtitle_streams)
            if selected_streams is None: # Cancelled or Timeout
                continue

            if not selected_streams: # None selected to remove
                continue

            self._listener.subname = ospath.basename(f_path)
            ext = ospath.splitext(f_path)[1]
            output_path = f"{ospath.splitext(f_path)[0]}_rmstream{ext}"

            cmd = [BinConfig.FFMPEG_NAME, "-hide_banner", "-loglevel", "error", "-i", f_path, "-map", "0"]
            for s_idx in selected_streams:
                cmd.extend(["-map", f"-0:{s_idx}"])

            cmd.extend(["-c", "copy", output_path])

            self.ffmpeg.clear()
            self._listener.subproc = await create_subprocess_exec(
                *cmd, stdout=PIPE, stderr=PIPE
            )

            _, stderr = await self._listener.subproc.communicate()
            code = self._listener.subproc.returncode

            if code == 0:
                await remove(f_path)
                await sync_to_async(ospath.rename, output_path, f_path)
            else:
                stderr = stderr.decode().strip() if stderr else "Unknown error"
                LOGGER.error(f"Stream removal failed for {f_path}: {stderr}")
                if await aiopath.exists(output_path):
                    await remove(output_path)

        return dl_path

    async def _select_streams(self, f_path, audio_streams, subtitle_streams):
        user_id = self._listener.user_id
        msg_id = self._listener.mid
        buttons = ButtonMaker()

        all_selectable = audio_streams + subtitle_streams

        for s in all_selectable:
            idx = s['index']
            lang = s.get('tags', {}).get('language', 'und')
            codec = s.get('codec_name', 'unknown')
            stype = s['codec_type']
            label = f"{stype.capitalize()} ({idx}): {lang} [{codec}]"
            buttons.data_button(f"☐ {label}", f"rms {user_id} {msg_id} {idx}")

        buttons.data_button("Cancel", f"rms {user_id} {msg_id} cancel", "footer")
        buttons.data_button("Done (60)", f"rms {user_id} {msg_id} done", "footer")

        prompt = await send_message(
            self._listener.message,
            f"<b>Select streams to REMOVE from:</b>\n<code>{ospath.basename(f_path)}</code>\n\n"
            f"<i>Selected (0):</i>\nNone",
            buttons.build_menu(1),
        )

        start_time = time()
        bot_cache[msg_id] = [[], False, False, start_time]

        try:
            while time() - start_time <= 60:
                await sleep(1)
                entry = bot_cache.get(msg_id)
                if entry is None or entry[1] or entry[2]:
                    break

            entry = bot_cache.get(msg_id, [[], False, True, start_time])
            selected, is_done, is_cancelled, _ = entry

            await delete_message(prompt)

            if is_cancelled:
                return None
            return selected
        finally:
            bot_cache.pop(msg_id, None)

async def rmstream_callback(_, query):
    message = query.message
    user_id = query.from_user.id
    data = query.data.split()

    if user_id != int(data[1]):
        return await query.answer("Not Yours!", show_alert=True)

    msg_id = int(data[2])
    if msg_id not in bot_cache:
        return await query.answer("Session expired!", show_alert=True)

    action = data[3]
    selected = bot_cache[msg_id][0]

    if action == "cancel":
        bot_cache[msg_id][2] = True
        await query.answer("Cancelled!")
        return

    if action == "done":
        bot_cache[msg_id][1] = True
        await query.answer("Confirmed!")
        return

    idx = int(action)
    if idx in selected:
        selected.remove(idx)
        await query.answer(f"Deselected stream {idx}")
    else:
        selected.append(idx)
        await query.answer(f"Selected stream {idx}")

    new_markup = message.reply_markup
    for row in new_markup.inline_keyboard:
        for btn in row:
            if btn.callback_data == query.data:
                if "☐" in btn.text:
                    btn.text = btn.text.replace("☐", "☑")
                else:
                    btn.text = btn.text.replace("☑", "☐")

    sel_display = ", ".join(map(str, sorted(selected))) if selected else "None"
    await edit_message(
        message,
        f"<b>Select streams to REMOVE:</b>\n\n"
        f"<i>Selected ({len(selected)}):</i>\n<code>{sel_display}</code>",
        new_markup
    )

TgClient.bot.add_handler(
    CallbackQueryHandler(rmstream_callback, filters=regex(r"^rms"))
)
