# This file is a part of hemanth (HTTPS://t.me/alonekingstarback)

import asyncio
from os import path as ospath, remove
from bot import LOGGER, threads
from bot.core.config_manager import BinConfig
from bot.helper.ext_utils.media_utils import get_media_info, FFMpeg

class RMStream:
    def __init__(self, listener):
        self._listener = listener
        self.error = ""
        self._ffmpeg = FFMpeg(listener)

    async def remove_streams(self, file_path, audio_indices, subtitle_indices):
        base_name, ext = ospath.splitext(file_path)
        output_file = f"{base_name}_rmstream{ext}"

        # Build maps
        maps = ["-map", "0:v:0"] # Keep first video stream
        for idx in audio_indices:
            maps.extend(["-map", f"0:{idx}"])
        for idx in subtitle_indices:
            maps.extend(["-map", f"0:{idx}"])

        cmd = [
            BinConfig.FFMPEG_NAME,
            "-hide_banner",
            "-loglevel", "error",
            "-progress", "pipe:1",
            "-i", file_path,
            *maps,
            "-c", "copy",
            "-threads", str(threads),
            output_file
        ]

        self._ffmpeg.clear()
        media_info = await get_media_info(file_path)
        if media_info:
            self._ffmpeg._total_time = media_info[0]

        LOGGER.info(f"RMStream started for {file_path}")
        self._listener.subproc = await asyncio.create_subprocess_exec(
            *cmd, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE
        )

        await self._ffmpeg._ffmpeg_progress()
        _, stderr = await self._listener.subproc.communicate()

        if self._listener.is_cancelled:
            if ospath.exists(output_file):
                remove(output_file)
            return None

        if self._listener.subproc.returncode == 0:
            LOGGER.info(f"RMStream successful: {output_file}")
            return output_file
        else:
            self.error = stderr.decode().strip()
            LOGGER.error(f"RMStream failed for {file_path}: {self.error}")
            if ospath.exists(output_file):
                remove(output_file)
            return None
