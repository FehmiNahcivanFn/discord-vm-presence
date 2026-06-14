"""
config.py — Proje ayarlarını yükler ve tutar.

.env dosyasından veya varsayılan değerlerden ayarları okur.
"""

import os
import sys
from dotenv import load_dotenv


# .env dosyasını yükle (proje kök dizininden)
_project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_env_path = os.path.join(_project_root, ".env")

if os.path.exists(_env_path):
    load_dotenv(_env_path)
else:
    print("[WARNING] .env file not found. Using default settings.")
    print(f"[WARNING] Expected location: {_env_path}")
    print("[WARNING] Copy .env.example to .env and configure it.")


# Discord Application Client ID
DISCORD_CLIENT_ID = os.getenv("DISCORD_CLIENT_ID", "your_discord_application_client_id")

# VM kontrol aralığı (saniye)
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", "10"))

# VBoxManage yolu
VBOXMANAGE_PATH = os.getenv("VBOXMANAGE_PATH", "VBoxManage")

# VBoxManage varsayılan Windows kurulum yolu
VBOXMANAGE_DEFAULT_PATH = r"C:\Program Files\Oracle\VirtualBox\VBoxManage.exe"

# VM adına göre Discord asset eşleştirmesi
VM_IMAGE_MAP = {
    "kali": "kali",
    "metasploit": "metasploit",      # Metasploit Framework
    "metasploitable": "metasploit",    # Metasploitable VM
    "windows": "windows",
    "ubuntu": "ubuntu",
    "debian": "debian",
    "arch": "arch",
    "linux": "linux",
    "fedora": "linux",
    "centos": "linux",
    "mint": "linux",
    "manjaro": "arch",
    "parrot": "linux",
}

# Varsayılan bilinmeyen VM görseli
DEFAULT_VM_IMAGE = "unknown_vm"

# Birden fazla VM görseli
MULTI_VM_IMAGE = "multi_vm"

# VirtualBox logosu (small image)
VIRTUALBOX_IMAGE = "virtualbox"

# Uygulama adı
APP_NAME = "VM Presence for Discord"


def validate_config():
    """Ayarları doğrular ve eksikleri bildirir."""
    errors = []

    if DISCORD_CLIENT_ID == "your_discord_application_client_id":
        errors.append(
            "[ERROR] Discord Client ID is not configured. "
            "Please set DISCORD_CLIENT_ID in your .env file."
        )

    if CHECK_INTERVAL < 1:
        errors.append(
            "[ERROR] CHECK_INTERVAL must be at least 1 second."
        )

    if errors:
        for error in errors:
            print(error)
        sys.exit(1)
