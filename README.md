# 🖥️ Discord VM Presence

**VirtualBox sanal makinelerini Discord Rich Presence olarak göster.**

Oracle VirtualBox'ta çalışan VM'leri otomatik algılar ve Discord durumunda gösterir — Kali Linux, Ubuntu, Windows, Metasploit ve daha fazlası için özel ikonlarla.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey?style=flat-square)
![Lisans](https://img.shields.io/badge/Lisans-MIT-green?style=flat-square)
![Discord](https://img.shields.io/badge/Discord-Rich%20Presence-5865F2?style=flat-square&logo=discord)

---

## ✨ Özellikler

- 🔍 **Otomatik algılama** — `VBoxManage` ile çalışan VM'leri bulur
- 🎨 **Özel ikonlar** — Kali, Ubuntu, Windows, Metasploit ve daha fazlası
- 🔄 **Canlı güncelleme** — her 10 saniyede bir kontrol eder (ayarlanabilir)
- 🧹 **Otomatik temizleme** — VM kapanınca durum otomatik temizlenir
- 🔌 **Otomatik yeniden bağlanma** — Discord yeniden başlarsa bağlantıyı kurar
- 🪟 **Windows & Linux** uyumlu
- ⚡ **venv desteği** — `baslat.bat` sanal ortamı otomatik algılar

---

## ⚙️ Gereksinimler

- Python **3.10+**
- Oracle **VirtualBox** kurulu olmalı
- **Discord masaüstü uygulaması** açık olmalı
- Bir **Discord Geliştirici Uygulaması** (ücretsiz)

---

## 🚀 Kurulum

### 1. Repoyu klonla

```bash
git clone https://github.com/FehmiNahcivanFn/discord-vm-presence.git
cd discord-vm-presence
```

### 2. Sanal ortam oluştur

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

### 3. Bağımlılıkları yükle

```bash
pip install -r requirements.txt
```

> **Yüklenen paketler:** `pypresence`, `python-dotenv`

### 4. Discord Uygulaması Oluştur

1. [Discord Geliştirici Portalı](https://discord.com/developers/applications) sayfasına git
2. **New Application** → bir isim ver (örn. `VM Presence`)
3. **Rich Presence** → **Art Assets** sekmesine git
4. `assets/` klasöründeki görselleri **tam bu isimlerle** yükle:

| Dosya | Asset Adı | Kullanım |
|-------|-----------|----------|
| `kali.jpg` | `kali` | Kali Linux VM |
| `ubuntu.png` | `ubuntu` | Ubuntu VM |
| `windows.png` | `windows` | Windows VM |
| `virtualbox.png` | `virtualbox` | Küçük ikon (her zaman görünür) |
| `metasploit.png` | `metasploit` | Metasploit / Metasploitable VM |
| `multi_vm.png` | `multi_vm` | Birden fazla VM açıkken |
| `unknown_vm.png` | `unknown_vm` | Tanınmayan VM'ler için |

5. **General Information** sayfasından **Application ID**'yi kopyala

### 5. Ortam değişkenlerini ayarla

```bash
cp .env.example .env
```

`.env` dosyasını aç ve Application ID'yi yapıştır:

```env
DISCORD_CLIENT_ID=your_discord_application_client_id
CHECK_INTERVAL=10
VBOXMANAGE_PATH=VBoxManage
```

> `DISCORD_CLIENT_ID` alanına Discord Geliştirici Portalı'ndan kopyaladığın **Application ID**'yi yapıştır.

### 6. Çalıştır

**Windows — Çift tıkla:**
```
baslat.bat
```

> `baslat.bat` otomatik olarak `venv` sanal ortamını algılar. Varsa `venv\Scripts\python.exe` ile, yoksa sistem Python'uyla çalışır.

**veya terminal ile:**
```bash
python src/main.py
```

---

## 🗂️ Proje Yapısı

```
discord-vm-presence/
├── src/
│   ├── main.py              # Ana giriş noktası
│   ├── config.py            # Ayarlar ve VM görsel haritası
│   ├── discord_presence.py  # Discord RPC yöneticisi
│   ├── virtualbox.py        # VBoxManage entegrasyonu
│   └── utils.py             # Yardımcı fonksiyonlar
├── assets/                  # Discord Rich Presence ikonları
├── .env.example             # Ortam değişkenleri şablonu
├── .env                     # Kendi ayarların (git'e eklenmez)
├── baslat.bat               # Windows tek tıklama başlatıcı
├── requirements.txt
└── README.md
```

---

## 🎮 Desteklenen VM Tipleri

| VM Adı İçeriyorsa | Gösterilen İkon | Asset Adı |
|------------------|----------------|-----------|
| `kali` | Kali Linux | `kali` |
| `metasploit` / `metasploitable` | Metasploit | `metasploit` |
| `ubuntu` | Ubuntu | `ubuntu` |
| `windows` | Windows | `windows` |
| `debian` | Debian | `debian`* |
| `arch` / `manjaro` | Arch Linux | `arch`* |
| `fedora` / `centos` / `mint` / `parrot` | Linux | `linux`* |
| Diğerleri | Bilinmeyen VM | `unknown_vm` |

> **\*** Bu asset'leri kendiniz Discord Rich Presence paneline eklemeniz gerekebilir. Yoksa otomatik olarak `unknown_vm` görseli kullanılır.

---

## 🔧 Yapılandırma

`.env` dosyasını düzenle:

```env
# Discord Geliştirici Portalı'ndan aldığın Application ID
DISCORD_CLIENT_ID=your_discord_application_client_id

# VM kontrolü aralığı (saniye)
CHECK_INTERVAL=10

# VBoxManage yolu — özel kurulum varsa tam yolu gir
# Örnek: VBOXMANAGE_PATH=C:\Program Files\Oracle\VirtualBox\VBoxManage.exe
VBOXMANAGE_PATH=VBoxManage
```

---

## 📋 Yeni VM Tipi Eklemek

`src/config.py` dosyasını aç ve `VM_IMAGE_MAP` sözlüğüne yeni satır ekle:

```python
VM_IMAGE_MAP = {
    "yeni_vm_adı": "discord_asset_adı",
    # ...
}
```

Ardından ilgili görseli Discord Rich Presence Art Assets'e yükle ve asset adının eşleştiğinden emin ol.

---

## 👨‍💻 Geliştirici

Bu proje **[@FehmiNahcivanFn](https://github.com/FehmiNahcivanFn)** tarafından tasarlanmış ve geliştirilmiştir.

Kendi hobi projelerim arasında yer alan bu araç, siber güvenlik ve sanallaştırma ile ilgilenen herkese ücretsiz ve açık kaynak olarak sunulmaktadır. Dilediğiniz gibi kullanabilir, fork'layabilir ve katkıda bulunabilirsiniz.

> Beğendiyseniz ⭐ vermeyi unutmayın!

---

## 🪪 Lisans

Bu proje **MIT Lisansı** ile lisanslanmıştır.

---

## 📄 Yasal Uyarı

Kali Linux, Ubuntu, Windows, VirtualBox logolarının tüm hakları ilgili şirketlere aittir.
Bu görseller yalnızca tanımlama amacıyla, ticari olmayan açık kaynak bir projede kullanılmaktadır.
