# Durum

Bu tablo projenin şu anki gerçek durumudur; ayrıntı `docs/` altındaki proje rehberindedir.
Her sürümde ya da doğrulamada güncellenir; `tools/durum-kontrol.mjs` CI'da tutarlılığını denetler (şablon: ysfdurak.com/sablonlar/durum).

| Alan | Değer |
|---|---|
| **Sürüm** | 0.1.0 |
| **Son doğrulama** | 2026-12-06 · Tutanak aracına "Pusula'ya aktar" bağlantısı (Pusula demosu, `#tutanak=`; Pusula PR #45 ile birlikte); rehberden Pusula'ya uçtan uca tarayıcı testi: 4 aksiyon iş oldu, 2 sorumlu eşleşti, konsol hatası yok. |
| **Test** | Derleme, iç bağlantı, sağlık listesi, proje durum kartları (`site-kontrolu.yml`) |
| **Demo** | https://ysfdurak.com/ |
| **Yayın** | Cloudflare Workers (`npm run deploy`) |
| **Bilinen sınır** | Proje durum kartları elle güncellenir; 120 günü geçen kart CI’ı durdurur. |
| **Sonraki adım** | Belirli bir iş yok; haftalık güncellik taramasında gözden geçirilir. |

Commit bilgisi bilerek bu tabloda yok: belge kendi commit'ini yazamaz; doğrulanan commit, CI çalıştırmasının özetinde görünür.
