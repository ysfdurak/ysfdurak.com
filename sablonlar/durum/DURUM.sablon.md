# Durum

Bu tablo projenin şu anki gerçek durumudur; ayrıntı `docs/` altındaki proje rehberindedir.
Her sürümde ya da doğrulamada güncellenir; `tools/durum-kontrol.mjs` CI'da tutarlılığını denetler.

| Alan | Değer |
|---|---|
| **Sürüm** | 0.1.0 (sürüm numarası yoksa: "sürüm numarası yok, yayın tarihleri sürüm notlarında") |
| **Son doğrulama** | YYYY-AA-GG · neyle doğrulandı (CI, elle Windows testi, uzman incelemesi…) |
| **Test** | Komut ve kapsam (ör. `npm test` · 120 test, her gönderimde) |
| **Demo** | Canlı adres ya da "yok" ve nedeni |
| **Yayın** | Nasıl yayımlanır (Cloudflare Workers / VPS Docker / GitHub Releases …) |
| **Bilinen sınır** | Henüz doğrulanmamış ya da kapsam dışı olan, ziyaretçinin bilmesi gereken kısım |
| **Sonraki adım** | Bir sonraki somut iş (kimde: ben / kullanıcı) |

Commit bilgisi bilerek bu tabloda yok: belge kendi commit'ini yazamaz; doğrulanan commit, CI çalıştırmasının özetinde görünür.
