# This file is a part of hemanth (HTTPS://t.me/alonekingstarback)

from time import time
from bot import LOGGER
from bot.helper.ext_utils.status_utils import (
    get_readable_file_size,
    EngineStatus,
    MirrorStatus,
    get_readable_time,
)

class CompressStatus:
    def __init__(self, listener, merger, gid):
        self.listener = listener
        self._merger = merger
        self._gid = gid
        self._start_time = time()
        self.engine = EngineStatus().STATUS_FFMPEG

    def gid(self):
        return self._gid

    def progress(self):
        return f"{self._merger._ffmpeg.progress_raw:.2f}%"

    def speed(self):
        return f"{get_readable_file_size(self._merger._ffmpeg.speed_raw)}/s"

    def processed_bytes(self):
        return get_readable_file_size(self._merger._ffmpeg.processed_bytes)

    def name(self):
        return self.listener.name

    def size(self):
        return get_readable_file_size(self.listener.size)

    def eta(self):
        return get_readable_time(self._merger._ffmpeg.eta_raw)

    def status(self):
        return MirrorStatus.STATUS_COMPRESSING

    def task(self):
        return self

    async def cancel_task(self):
        LOGGER.info(f"Cancelling Compression: {self.listener.name}")
        self.listener.is_cancelled = True
        if (
            self.listener.subproc is not None
            and self.listener.subproc.returncode is None
        ):
            try:
                self.listener.subproc.kill()
            except Exception:
                pass
        await self.listener.on_upload_error("Compression stopped by user!")
