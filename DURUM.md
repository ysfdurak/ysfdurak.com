# Durum

Bu tablo projenin şu anki gerçek durumudur; ayrıntı `docs/` altındaki proje rehberindedir.
Her sürümde ya da doğrulamada güncellenir; `tools/durum-kontrol.mjs` CI'da tutarlılığını denetler (şablon: ysfdurak.com/sablonlar/durum).

| Alan | Değer |
|---|---|
| **Sürüm** | 0.1.0 |
| **Son doğrulama** | 2026-12-06 · Yeni rehber kümesi 08 "Excel ve Veri Analizi" (araç: Kesit Excel): DÜŞEYARA ve özet tablo rehberleri; tüm formüller ve örnek sonuçlar Kesit Excel formül motorunda doğrulandı; derleme, iç bağlantılar (87 sayfa, kırık yok), 390/1350 px tarayıcı testi (taşma ve konsol hatası yok). |
| **Test** | Derleme, iç bağlantı, sağlık listesi, proje durum kartları (`site-kontrolu.yml`) |
| **Demo** | https://ysfdurak.com/ |
| **Yayın** | Cloudflare Workers (`npm run deploy`) |
| **Bilinen sınır** | Proje durum kartları elle güncellenir; 120 günü geçen kart CI’ı durdurur. |
| **Sonraki adım** | Belirli bir iş yok; haftalık güncellik taramasında gözden geçirilir. |

Commit bilgisi bilerek bu tabloda yok: belge kendi commit'ini yazamaz; doğrulanan commit, CI çalıştırmasının özetinde görünür.
