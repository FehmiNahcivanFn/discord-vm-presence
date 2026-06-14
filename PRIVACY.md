# Gizlilik Politikası

**VM Presence for Discord**
Son güncelleme: 14 Haziran 2026

## Genel Bakış

VM Presence for Discord, Oracle VirtualBox sanal makinelerinizi Discord Rich Presence durumunda gösteren, açık kaynaklı ve yerel çalışan bir uygulamadır. Bu Gizlilik Politikası hangi verilerin toplandığını ve toplanmadığını açıklar.

## Veri Toplama

**Bu uygulama hiçbir kişisel veri toplamaz, depolamaz, iletmez veya paylaşmaz.**

Uygulama:
- ❌ Kişisel bilgi TOPLAMAZ
- ❌ Harici sunuculara veri GÖNDERMEZ
- ❌ Uzaktan log veya kullanım verisi SAKLAMAZ
- ❌ Hesap kaydı GEREKTİRMEZ
- ❌ Çerez veya takip teknolojisi KULLANMAZ

## Yerel Olarak Kullanılan Veriler

Uygulama yalnızca **kendi bilgisayarında** şu bilgileri okur:

| Veri | Amaç | Uzakta Saklanır mı? |
|------|------|-------------------|
| Çalışan VirtualBox VM adları | Discord Rich Presence'da gösterim | Hayır |
| Discord Client ID (`.env` dosyasından) | Yerel Discord RPC bağlantısı | Hayır |

Tüm işlemler yalnızca kendi bilgisayarında gerçekleşir. Hiçbir veri bilgisayarından çıkmaz — VM adının Discord durumunda görünmesi hariç (bu, kendi Discord gizlilik ayarlarına bağlıdır).

## Üçüncü Taraf Hizmetler

Bu uygulama şunlarla etkileşime girer:
- **Discord** — Rich Presence, bilgisayarındaki resmi Discord masaüstü uygulaması üzerinden gösterilir. Discord'un kendi Gizlilik Politikası geçerlidir: https://discord.com/privacy
- **Oracle VirtualBox** — VM listesi yerel olarak `VBoxManage` ile okunur. Oracle'a hiçbir veri gönderilmez.

## Discord Rich Presence

Discord durumun (örn. "Kali Linux Çalıştırılıyor") kendi Discord gizlilik ayarlarına göre diğer kullanıcılara görünür. Bu uygulama durumunun kimin tarafından görüleceğini kontrol etmez. Durumu temizlemek için uygulamayı istediğin zaman kapatabilirsin.

## Açık Kaynak

Bu uygulama tamamen açık kaynaklıdır. Tüm kaynak kodunu inceleyebilirsin:
https://github.com/FehmiNahcivanFn/discord-vm-presence

## Politika Değişiklikleri

Bu Gizlilik Politikasındaki değişiklikler bu belgede güncellenmiş tarihle yansıtılacaktır.

## İletişim

Bu Gizlilik Politikası hakkında sorularınız için lütfen GitHub deposunda bir issue açın.
