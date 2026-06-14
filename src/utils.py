"""
utils.py — Yardımcı fonksiyonlar.

VM adı normalize etme, image key seçme ve metin formatlama işlemlerini içerir.
"""

from config import VM_IMAGE_MAP, DEFAULT_VM_IMAGE


def detect_vm_type(vm_name: str) -> str:
    """
    VM adına göre işletim sistemi tipini algılar.

    Parametre:
        vm_name: VirtualBox'tan alınan VM adı.

    Döndürür:
        Discord asset key (örn: "kali", "windows", "ubuntu", "unknown_vm").
    """
    name = vm_name.lower()

    for keyword, image_key in VM_IMAGE_MAP.items():
        if keyword in name:
            return image_key

    return DEFAULT_VM_IMAGE


def get_large_text(vm_name: str) -> str:
    """
    VM adına göre large_text alanını oluşturur.

    Parametre:
        vm_name: VM adı.

    Döndürür:
        Discord large_text metni (örn: "Kali Linux VM").
    """
    return f"{vm_name} VM"


def format_vm_list(vm_names: list[str], max_display: int = 2) -> str:
    """
    VM listesini kısa bir metin olarak formatlar.

    Eğer VM sayısı max_display'den fazlaysa kısaltılmış gösterim yapar.

    Örnekler:
        ["Kali Linux"] -> "Kali Linux"
        ["Kali Linux", "Windows 10"] -> "Kali Linux, Windows 10"
        ["Kali Linux", "Windows 10", "Ubuntu"] -> "Kali Linux, Windows 10 + 1 more"

    Parametreler:
        vm_names: VM adları listesi.
        max_display: Tam olarak gösterilecek maksimum VM sayısı.

    Döndürür:
        Formatlanmış VM listesi metni.
    """
    if not vm_names:
        return ""

    if len(vm_names) <= max_display:
        return ", ".join(vm_names)

    displayed = ", ".join(vm_names[:max_display])
    remaining = len(vm_names) - max_display
    return f"{displayed} + {remaining} more"


def log(level: str, message: str) -> None:
    """
    Terminale formatlanmış log mesajı yazar.

    Parametreler:
        level: Log seviyesi (INFO, WARNING, ERROR).
        message: Log mesajı.
    """
    print(f"[{level}] {message}")
