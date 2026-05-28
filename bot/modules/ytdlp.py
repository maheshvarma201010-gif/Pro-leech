
from ast import literal_eval
from asyncio import Event, wait_for
from functools import partial
from time import time

from httpx import AsyncClient
from aiofiles.os import path as aiopath
from yt_dlp import YoutubeDL
from pyrogram.filters import regex, user
from pyrogram.handlers import CallbackQueryHandler

from bot import DOWNLOAD_DIR, LOGGER, bot_loop, task_dict_lock
from bot.core.config_manager import Config
from bot.core.tg_client import TgClient
from bot.helper.ext_utils.bot_utils import (
    COMMAND_USAGE,
    arg_parser,
    new_task,
    sync_to_async,
from bot.helper.ext_utils.links_utils import is_url
from bot.helper.ext_utils.task_manager import pre_task_check, register_task_for_limit_check
from bot.helper.ext_utils.db_handler import database
from bot.helper.ext_utils.status_utils import get_readable_file_size, get_readable_time
from bot.helper.listeners.task_listener import TaskListener
from bot.helper.mirror_leech_utils.download_utils.yt_dlp_download import YoutubeDLHelper
from bot.helper.telegram_helper.button_build import ButtonMaker
from bot.helper.telegram_helper.message_utils import (
    auto_delete_message,
    delete_links,
    delete_message,
    edit_message,
    send_message,

@new_task
    message = query.message

    if data[1] == "dict":
        b_name = data[2]
    elif data[1] == "mp3":
    elif data[1] == "audio":
    elif data[1] == "aq":
        if data[2] == "back":
        else:
    elif data[1] == "back":
    elif data[1] == "cancel":
        obj.qual = None
        obj.listener.is_cancelled = True
    else:
        if data[1] == "sub":
            obj.qual = obj.formats[data[2]][data[3]][1]
        elif "|" in data[1]:
            obj.qual = obj.formats[data[1]]
        else:
            obj.qual = data[1]

class YtSelection:
        self.listener = listener
        self._is_m4a = False
        self._reply_to = None
        self._timeout = 120
        self._is_playlist = False
        self._main_buttons = None
        self.formats = {}
        self.qual = None

        handler = self.listener.client.add_handler(
            CallbackQueryHandler(
            group=-1,
        try:
        except Exception:
            self.qual = None
            self.listener.is_cancelled = True
        finally:

        if "entries" in result:
            self._is_playlist = True
            for i in ["144", "240", "360", "480", "720", "1080", "1440", "2160"]:
                video_format = f"bv*[height<=?{i}][ext=mp4]+ba[ext=m4a]/b[height<=?{i}]"
                b_data = f"{i}|mp4"
                self.formats[b_data] = video_format
                video_format = f"bv*[height<=?{i}][ext=webm]+ba/b[height<=?{i}]"
                b_data = f"{i}|webm"
                self.formats[b_data] = video_format
        else:
            if format_dict is not None:
                for item in format_dict:
                        format_id = item["format_id"]

                            size = item["filesize"]
                            size = item["filesize_approx"]
                        else:
                            size = 0

                                self._is_m4a = True
                            v_format = format_id
                            height = item["height"]
                            ext = item["ext"]
                            b_name = f"{height}p{fps}-{ext}"
                            ba_ext = (
                                "[ext=m4a]" if self._is_m4a and ext == "mp4" else ""
                            v_format = f"{format_id}+ba{ba_ext}/b[height=?{height}]"
                        else:
                            continue

                            size,
                            v_format,
                        ]

                    else:
        self._reply_to = await send_message(
            self.listener.message, msg, self._main_buttons
        if not self.listener.is_cancelled:
        return self.qual

        if self._is_playlist:
        else:

        tbr_dict = self.formats[b_name]

        i = "s" if self._is_playlist else ""
        audio_qualities = [64, 128, 320]
        for q in audio_qualities:
            audio_format = f"ba/b-mp3-{q}"

        i = "s" if self._is_playlist else ""
        for frmt in ["aac", "alac", "flac", "m4a", "opus", "vorbis", "wav"]:
            audio_format = f"ba/b-{frmt}-"

        i = "s" if self._is_playlist else ""
            audio_format = f"{format}{qual}"

        if result is None:
        return result

        resp = await client.get(
            f"https://diskuploader.entertainvideo.com/v1/file/cdnurl?param={key}"
    if resp.status_code == 200:
        link = resp_json["source"]
        if not name:
            name = resp_json["filename"]
    return name, link

    def __init__(
        self,
        client,
        message,
        is_leech=False,
        same_dir=None,
        bulk=None,
        multi_tag=None,
        options="",
        **kwargs,
        if same_dir is None:
            same_dir = {}
        if bulk is None:
            bulk = []
        self.message = message
        self.client = client
        self.multi_tag = multi_tag
        self.options = options
        self.same_dir = same_dir
        self.bulk = bulk
        self.is_ytdlp = True
        self.is_leech = is_leech

        qual = ""

        if check_msg:
            await auto_delete_message(
            return

        registered, limit_msg = await register_task_for_limit_check(
            self.user_id, self.message
        if not registered:
            return

        args = {
            "-doc": False,
            "-med": False,
            "-s": False,
            "-b": False,
            "-z": False,
            "-zim": False,
            "-zipimage": False,
            "-zipimages": False,
            "-sv": False,
            "-ss": False,
            "-f": False,
            "-fd": False,
            "-fu": False,
            "-hl": False,
            "-bt": False,
            "-ut": False,
            "-i": 0,
            "-sp": 0,
            "link": "",
            "-m": "",
            "-meta": "",
            "-opt": {},
            "-n": "",
            "-up": "",
            "-rcf": "",
            "-t": "",
            "-ca": "",
            "-cv": "",

            "-tl": "",
            "-mv": False,
            "-as": False,
        }

            return

        try:
        except Exception:
            self.multi = 0

        try:
            if args["-ff"]:
                    self.ffmpeg_cmds = args["-ff"]
                else:
                        raise ValueError(
                    self.ffmpeg_cmds = parsed
        except Exception as e:
            self.ffmpeg_cmds = None

        try:
            if args["-opt"]:
                    raise ValueError(
                opt = parsed_opt
            else:
                opt = {}
        except Exception as e:
            opt = {}

        self.select = args["-s"]
        self.name = args["-n"]
        self.up_dest = args["-up"]
        self.rc_flags = args["-rcf"]
        self.link = args["link"]
        self.compress = args["-z"]
        self.zip_images = (
            args["-zim"] or args["-zipimage"] or args["-zipimages"]
        self.thumb = args["-t"]
        self.split_size = args["-sp"]
        self.sample_video = args["-sv"]
        self.screen_shots = args["-ss"] if Config.SCREENSHOTS_MODE else False
        self.force_run = args["-f"]
        self.force_download = args["-fd"]
        self.force_upload = args["-fu"]
        self.convert_audio = args["-ca"]
        self.convert_video = args["-cv"]

        self.merge_video = args["-mv"]
        self.audio_split = args["-as"]

        self.hybrid_leech = args["-hl"]
        self.thumbnail_layout = args["-tl"]
        self.as_doc = args["-doc"]
        self.as_med = args["-med"]
        self.bot_trans = args["-bt"]
        self.user_trans = args["-ut"]
        if meta := args["-meta"]:
            self.metadata_dict = args["-meta"] or

        is_bulk = args["-b"]

        bulk_start = 0
        bulk_end = 0
        reply_to = None

            bulk_start = dargs[0] or None
                bulk_end = dargs[1] or None
            is_bulk = True

        if not is_bulk:
            if self.multi > 0:
                if self.folder_name:
                    async with task_dict_lock:
                        if self.folder_name in self.same_dir:
                            for fd_name in self.same_dir:
                                if fd_name != self.folder_name:
                                    self.same_dir[fd_name]["total"] -= 1
                        elif self.same_dir:
                            self.same_dir[self.folder_name] = {
                                "total": self.multi,
                                "tasks": {self.mid},
                            }
                            for fd_name in self.same_dir:
                                if fd_name != self.folder_name:
                                    self.same_dir[fd_name]["total"] -= 1
                        else:
                            self.same_dir = {
                                self.folder_name: {
                                    "total": self.multi,
                                    "tasks": {self.mid},
                                }
                            }
                elif self.same_dir:
                    async with task_dict_lock:
                        for fd_name in self.same_dir:
                            self.same_dir[fd_name]["total"] -= 1
        else:
            await database.remove_shared_task(
                self.message.id, TgClient.ID, user_id=self.user_id
            return

            del self.bulk[0]

        path = f"{DOWNLOAD_DIR}{self.mid}{self.folder_name}"

            await send_message(
                self.message, COMMAND_USAGE["yt"][0], COMMAND_USAGE["yt"][1]
            return

        if "mdisk.me" in self.link:

        try:
        except Exception as e:
            return

        cookie_to_use = (
            usr_cookie
            else "cookies.txt"
        LOGGER.info(
            f"Using cookies.txt file: {cookie_to_use} | User ID : {self.user_id}"

        options = {"usenetrc": True, "cookiefile": cookie_to_use}
        if opt:
                if key in ["postprocessors", "download_ranges"]:
                    continue
                if key == "format" and not self.select:
                        qual = value
                        continue
                    else:
                        qual = value
                options[key] = value
        options["playlist_items"] = "0"
        try:
        except Exception as e:
            return
        finally:

        if not qual:
            if qual is None:
                return

        playlist = "entries" in result

