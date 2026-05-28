# This file is a part of hemanth (HTTPS://t.me/alonekingstarback)

import asyncio
from os import path as ospath, remove
from bot import LOGGER, threads
from bot.core.config_manager import BinConfig
from bot.helper.ext_utils.media_utils import get_media_info, FFMpeg

class CompressVideo:
    def __init__(self, listener):
        self._listener = listener
        self.error = ""
        self._ffmpeg = FFMpeg(listener)

    async def compress(self, video_file, quality):
        # We need to determine the scale
        scale = ""
        if quality == "144p":
            scale = "scale=-2:144"
        elif quality == "240p":
            scale = "scale=-2:240"
        elif quality == "360p":
            scale = "scale=-2:360"
        elif quality == "480p":
            scale = "scale=-2:480"
        elif quality == "720p":
            scale = "scale=-2:720"
        elif quality == "1080p":
            scale = "scale=-2:1080"
        elif quality == "2160p" or quality == "4k":
            scale = "scale=-2:2160"

        output_file = f"{ospath.splitext(video_file)[0]}_compressed.mkv"

        cmd = [
            BinConfig.FFMPEG_NAME,
            "-hide_banner",
            "-loglevel", "error",
            "-progress", "pipe:1",
            "-i", video_file,
            "-c:v", "libx265",
            "-crf", "28",
            "-preset", "faster",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-b:a", "128k",
            "-threads", str(threads)
        ]

        if scale:
            cmd.extend(["-vf", scale])

        cmd.append(output_file)

        self._ffmpeg.clear()
        media_info = await get_media_info(video_file)
        if media_info:
            self._ffmpeg._total_time = media_info[0]

        LOGGER.info(f"Compression started for {video_file} with quality {quality}")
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
            LOGGER.info(f"Compression successful: {output_file}")
            return output_file
        else:
            self.error = stderr.decode().strip()
            LOGGER.error(f"Compression failed for {video_file}: {self.error}")
            if ospath.exists(output_file):
                remove(output_file)
            return None
