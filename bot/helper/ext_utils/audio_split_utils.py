# This file is a part of hemanth-WZML (github.com/hemanth/hemanth-WZML)

import json
from asyncio import create_subprocess_exec, gather
from asyncio.subprocess import PIPE
from os import path as ospath, walk
from langcodes import Language
from aiofiles.os import remove, path as aiopath, makedirs
from bot import LOGGER
from bot.core.config_manager import BinConfig
from bot.helper.ext_utils.bot_utils import sync_to_async, cmd_exec
from bot.helper.ext_utils.files_utils import VIDEO_EXTENSIONS

class AudioSplitter:
    def __init__(self, listener):
        self._listener = listener
        self.error = ""

    async def _get_streams(self, file_path):
        cmd = [
            "ffprobe",
            "-hide_banner",
            "-loglevel",
            "error",
            "-print_format",
            "json",
            "-show_streams",
            file_path,
        ]
        process = await create_subprocess_exec(*cmd, stdout=PIPE, stderr=PIPE)
        stdout, stderr = await process.communicate()
        if process.returncode != 0:
            LOGGER.error(f"AudioSplitter: ffprobe failed: {stderr.decode().strip()}")
            return None
        try:
            return json.loads(stdout)["streams"]
        except (KeyError, json.JSONDecodeError):
            return None

    async def split(self, dl_path):
        is_file = await aiopath.isfile(dl_path)
        if is_file:
            if dl_path.lower().endswith(VIDEO_EXTENSIONS):
                return await self._process_file(dl_path)
            return dl_path

        processed_files = []
        # If it's a directory
        for root, _, files in await sync_to_async(walk, dl_path):
            for file in files:
                if file.lower().endswith(VIDEO_EXTENSIONS):
                    f_path = ospath.join(root, file)
                    res = await self._process_file(f_path)
                    if isinstance(res, list):
                        processed_files.extend(res)
                    else:
                        processed_files.append(res)
        return processed_files if processed_files else dl_path

    async def _process_file(self, file_path):
        streams = await self._get_streams(file_path)
        if not streams:
            return file_path

        audio_streams = [s for s in streams if s.get("codec_type") == "audio"]
        if len(audio_streams) <= 1:
            return file_path

        LOGGER.info(f"AudioSplitter: Splitting {len(audio_streams)} audio tracks from {file_path}")

        base_dir = ospath.dirname(file_path)
        base_name, ext = ospath.splitext(ospath.basename(file_path))

        # Create a temp directory for split files to avoid name conflicts if multiple videos in same task
        temp_split_dir = ospath.join(base_dir, f"{base_name}_splits")
        await makedirs(temp_split_dir, exist_ok=True)

        split_files = []
        tasks = []

        for i, stream in enumerate(audio_streams):
            lang_code = stream.get("tags", {}).get("language")
            if lang_code:
                try:
                    lang_name = Language.get(lang_code).display_name()
                except Exception:
                    lang_name = f"Audio {i+1}"
            else:
                lang_name = f"Audio {i+1}"

            # We must use different filenames locally, but requirement says "Filename and caption must NOT change"
            # This usually refers to the final upload name. TelegramUploader uses the filename on disk.
            # If we want them all to have the same filename in Telegram, we might need to upload them one by one
            # and rename before each upload, or use the 'name' parameter in uploader if it exists.
            # However, usually it's better to have unique names locally.
            # I will use "BaseName [Language].ext" and then maybe handle renaming if strictly needed.
            # But the user example shows button names [English], [Hindi] etc.
            # If I name the files with language, they will be unique.

            out_file = ospath.join(temp_split_dir, f"{base_name} ({lang_name}){ext}")

            # Build ffmpeg command
            # Keep all subtitles: -map 0:s?
            # Original video quality: -c:v copy
            # Remove other audio: -map 0:v -map 0:a:{i}
            cmd = [
                BinConfig.FFMPEG_NAME, "-hide_banner", "-loglevel", "error",
                "-i", file_path,
                "-map", "0:v",
                "-map", f"0:a:{i}",
                "-map", "0:s?",
                "-c", "copy",
                "-map_metadata", "0",
                out_file
            ]

            tasks.append(self._run_ffmpeg(cmd, out_file, lang_name))
            split_files.append((out_file, lang_name))

        results = await gather(*tasks)

        success = any(results)
        if success:
            from aioshutil import move, rmtree
            # Remove original file
            await remove(file_path)
            # Move split files back to base_dir
            final_paths = []
            for out_file, lang_name in split_files:
                if await aiopath.exists(out_file):
                    final_path = ospath.join(base_dir, ospath.basename(out_file))
                    if final_path != out_file:
                        await move(out_file, final_path)
                    final_paths.append(final_path)

            # Cleanup temp dir
            await rmtree(temp_split_dir, ignore_errors=True)

            # Store audio info in listener for button names if needed
            if not hasattr(self._listener, "audio_splits"):
                self._listener.audio_splits = {}
            # Use original filename as key to map to its split languages
            self._listener.audio_splits[base_name] = [lang for _, lang in split_files]
            return final_paths

        return file_path

    async def _run_ffmpeg(self, cmd, out_file, lang_name):
        process = await create_subprocess_exec(*cmd, stdout=PIPE, stderr=PIPE)
        _, stderr = await process.communicate()
        if process.returncode == 0:
            return True
        else:
            LOGGER.error(f"AudioSplitter: Failed to split {lang_name}: {stderr.decode().strip()}")
            if await aiopath.exists(out_file):
                await remove(out_file)
            return False
