"""
main.py — VM Presence for Discord ana giriş dosyası.

VirtualBox sanal makinelerini algılayarak Discord Rich Presence üzerinde gösterir.
"""

import sys
import os
import time
import signal

# Çıktı tamponlamasını devre dışı bırak (CMD'de çıktı anında görünsün)
os.environ["PYTHONUNBUFFERED"] = "1"
sys.stdout.reconfigure(line_buffering=True)
sys.stderr.reconfigure(line_buffering=True)

from config import CHECK_INTERVAL, APP_NAME, validate_config
from virtualbox import get_running_vms
from discord_presence import DiscordPresenceManager
from utils import log


def main():
    """Programın ana döngüsü."""

    # Banner
    print("=" * 50)
    print(f"  {APP_NAME}")
    print("  Show your VMs on Discord")
    print("=" * 50)
    print()

    # Ayarları doğrula
    validate_config()

    # VBoxManage kontrolü
    log("INFO", "Checking VirtualBox installation...")
    try:
        vms = get_running_vms()
        log("INFO", "VirtualBox detected successfully.")
    except FileNotFoundError as e:
        log("ERROR", str(e))
        log("ERROR", "Oracle VM VirtualBox is not installed or VBoxManage path is incorrect.")
        sys.exit(1)

    # Discord RPC bağlantısı
    presence = DiscordPresenceManager()

    log("INFO", "Connecting to Discord RPC...")
    if not presence.connect():
        log("ERROR", "Could not connect to Discord. Exiting.")
        sys.exit(1)

    # Program kapanırken Presence temizle
    def cleanup(sig=None, frame=None):
        print()  # Yeni satır
        log("INFO", "Shutting down...")
        presence.disconnect()
        log("INFO", f"{APP_NAME} stopped.")
        sys.exit(0)

    signal.signal(signal.SIGINT, cleanup)
    signal.signal(signal.SIGTERM, cleanup)

    log("INFO", f"{APP_NAME} started. Checking every {CHECK_INTERVAL} seconds.")
    log("INFO", "Press Ctrl+C to stop.")
    print()

    # Önceki VM listesini takip et
    previous_vms: list[str] = []

    # Ana döngü
    while True:
        try:
            # Discord bağlantısı kopmuşsa yeniden bağlan
            if not presence.is_connected:
                log("INFO", "Attempting to reconnect to Discord...")
                if not presence.connect():
                    log("WARNING", f"Reconnection failed. Retrying in {CHECK_INTERVAL} seconds...")
                    time.sleep(CHECK_INTERVAL)
                    continue

            # Çalışan VM'leri al
            try:
                running_vms = get_running_vms()
            except FileNotFoundError as e:
                log("ERROR", str(e))
                time.sleep(CHECK_INTERVAL)
                continue

            # VM durumu değişmişse logla
            if running_vms != previous_vms:
                if running_vms:
                    vm_list = ", ".join(running_vms)
                    log("INFO", f"Running VMs detected: {vm_list}")
                else:
                    log("INFO", "No running VMs detected.")
                previous_vms = running_vms.copy()

            # Discord Presence güncelle
            if len(running_vms) == 0:
                presence.clear_presence()
            elif len(running_vms) == 1:
                presence.update_single_vm(running_vms[0])
            else:
                presence.update_multi_vm(running_vms)

            # Sonraki kontrole kadar bekle
            time.sleep(CHECK_INTERVAL)

        except KeyboardInterrupt:
            cleanup()
        except Exception as e:
            log("ERROR", f"Unexpected error: {e}")
            time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()
