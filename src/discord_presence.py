"""
discord_presence.py — Discord Rich Presence işlemleri.

Discord RPC bağlantısını kurar, VM durumuna göre Presence günceller ve temizler.
"""

import time
from pypresence import Presence, exceptions as rpc_exceptions

from config import (
    DISCORD_CLIENT_ID,
    VIRTUALBOX_IMAGE,
    MULTI_VM_IMAGE,
)
from utils import detect_vm_type, get_large_text, format_vm_list, log


class DiscordPresenceManager:
    """Discord Rich Presence yöneticisi."""

    def __init__(self):
        self._rpc: Presence | None = None
        self._connected: bool = False
        self._start_time: int = int(time.time())
        self._current_state: str | None = None  # Gereksiz güncellemeleri önlemek için

    def connect(self) -> bool:
        """
        Discord RPC bağlantısını kurar.

        Döndürür:
            True: Bağlantı başarılıysa.
            False: Bağlantı başarısızsa.
        """
        try:
            self._rpc = Presence(DISCORD_CLIENT_ID)
            self._rpc.connect()
            self._connected = True
            self._start_time = int(time.time())
            log("INFO", "Connected to Discord RPC.")
            return True
        except rpc_exceptions.InvalidID:
            log("ERROR", "Invalid Discord Client ID. Please check your .env file.")
            return False
        except Exception as e:
            # ConnectionRefusedError, FileNotFoundError vb.
            log("ERROR", f"Discord RPC connection failed. Please open Discord desktop app. ({e})")
            return False

    def disconnect(self) -> None:
        """Discord RPC bağlantısını kapatır ve durumu temizler."""
        if self._rpc and self._connected:
            try:
                self._rpc.clear()
                self._rpc.close()
                log("INFO", "Discord RPC disconnected. Presence cleared.")
            except Exception:
                pass
            finally:
                self._connected = False
                self._current_state = None

    @property
    def is_connected(self) -> bool:
        """Bağlantı durumunu döndürür."""
        return self._connected

    def update_single_vm(self, vm_name: str) -> None:
        """
        Tek VM açıkken Discord Presence günceller.

        Parametre:
            vm_name: Çalışan VM adı.
        """
        state_key = f"single:{vm_name}"
        if self._current_state == state_key:
            return  # Aynı durum, güncelleme yapma

        vm_type = detect_vm_type(vm_name)

        try:
            self._rpc.update(
                details=f"Running {vm_name}",
                state="Oracle VM VirtualBox",
                large_image=vm_type,
                large_text=get_large_text(vm_name),
                small_image=VIRTUALBOX_IMAGE,
                small_text="Oracle VM VirtualBox",
                start=self._start_time,
            )
            self._current_state = state_key
            log("INFO", f"Discord Presence updated: Running {vm_name}")
        except Exception as e:
            log("ERROR", f"Failed to update Discord Presence: {e}")
            self._handle_disconnect()

    def update_multi_vm(self, vm_names: list[str]) -> None:
        """
        Birden fazla VM açıkken Discord Presence günceller.

        Parametre:
            vm_names: Çalışan VM adlarının listesi.
        """
        count = len(vm_names)
        vm_list_text = format_vm_list(vm_names)
        state_key = f"multi:{vm_list_text}"

        if self._current_state == state_key:
            return  # Aynı durum, güncelleme yapma

        try:
            self._rpc.update(
                details=f"Running {count} Virtual Machines",
                state=vm_list_text,
                large_image=MULTI_VM_IMAGE,
                large_text="Multiple Virtual Machines",
                small_image=VIRTUALBOX_IMAGE,
                small_text="Oracle VM VirtualBox",
                start=self._start_time,
            )
            self._current_state = state_key
            log("INFO", f"Discord Presence updated: Running {count} Virtual Machines")
        except Exception as e:
            log("ERROR", f"Failed to update Discord Presence: {e}")
            self._handle_disconnect()

    def clear_presence(self) -> None:
        """Discord Presence durumunu temizler."""
        if self._current_state is None:
            return  # Zaten temiz

        try:
            self._rpc.clear()
            self._current_state = None
            log("INFO", "Discord Presence cleared.")
        except Exception as e:
            log("ERROR", f"Failed to clear Discord Presence: {e}")
            self._handle_disconnect()

    def _handle_disconnect(self) -> None:
        """Bağlantı koptuğunda yeniden bağlanmayı dener."""
        self._connected = False
        self._current_state = None
        log("WARNING", "Discord connection lost. Will attempt to reconnect...")
