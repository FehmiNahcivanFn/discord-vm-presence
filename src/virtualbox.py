"""
virtualbox.py — VirtualBox ile ilgili işlemler.

VBoxManage komutunu kullanarak çalışan sanal makineleri tespit eder.
"""

import subprocess
import re
import os
import shutil

from config import VBOXMANAGE_PATH, VBOXMANAGE_DEFAULT_PATH
from utils import log


def _find_vboxmanage() -> str | None:
    """
    VBoxManage yolunu bulur.

    Öncelik sırası:
    1. .env dosyasındaki VBOXMANAGE_PATH
    2. Sistem PATH'i
    3. Varsayılan Windows kurulum yolu

    Döndürür:
        VBoxManage yolu veya bulunamazsa None.
    """
    # 1. .env'deki yolu kontrol et
    if VBOXMANAGE_PATH != "VBoxManage":
        # Kullanıcı özel bir yol belirtmiş
        if os.path.isfile(VBOXMANAGE_PATH):
            return VBOXMANAGE_PATH
        else:
            log("WARNING", f"Specified VBoxManage path not found: {VBOXMANAGE_PATH}")

    # 2. Sistem PATH'ini kontrol et
    path_result = shutil.which("VBoxManage")
    if path_result:
        return path_result

    # 3. Varsayılan Windows kurulum yolunu kontrol et
    if os.path.isfile(VBOXMANAGE_DEFAULT_PATH):
        return VBOXMANAGE_DEFAULT_PATH

    return None


def get_running_vms() -> list[str]:
    """
    VirtualBox üzerinde çalışan sanal makinelerin isimlerini döndürür.

    VBoxManage list runningvms komutunu çalıştırır ve çıktıyı parse eder.

    Döndürür:
        Çalışan VM isimlerinin listesi. Hata durumunda boş liste.

    Fırlatır:
        FileNotFoundError: VBoxManage bulunamazsa.
    """
    vboxmanage = _find_vboxmanage()

    if not vboxmanage:
        raise FileNotFoundError(
            "VBoxManage not found. "
            "Please check your VirtualBox installation or set VBOXMANAGE_PATH in .env file.\n"
            f"Expected default path: {VBOXMANAGE_DEFAULT_PATH}"
        )

    try:
        result = subprocess.run(
            [vboxmanage, "list", "runningvms"],
            capture_output=True,
            text=True,
            timeout=10,
        )

        output = result.stdout.strip()

        if not output:
            return []

        # VM isimlerini çıktıdan ayıkla
        # Örnek satır: "Kali Linux" {a1b2c3d4-0000-1111-2222-abcdef123456}
        vm_names = re.findall(r'"(.+?)"', output)
        return vm_names

    except subprocess.TimeoutExpired:
        log("ERROR", "VBoxManage command timed out.")
        return []
    except PermissionError:
        log("ERROR", f"Permission denied when running: {vboxmanage}")
        return []
    except Exception as e:
        log("ERROR", f"Failed to get running VMs: {e}")
        return []
