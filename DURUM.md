# Durum

Bu tablo projenin şu anki gerçek durumudur; ayrıntı `docs/` altındaki proje rehberindedir.
Her sürümde ya da doğrulamada güncellenir; `tools/durum-kontrol.mjs` CI'da tutarlılığını denetler (şablon: ysfdurak.com/sablonlar/durum).

| Alan | Değer |
|---|---|
| **Sürüm** | 0.1.0 |
| **Son doğrulama** | 2026-12-06 · İngilizce rehber pilotu: /en/guides/ (2 grup) ve 4 rehber (WBGT, NIOSH, REBA, Yamazumi), Türkçe karşılıklarıyla hreflang eşleşmesi, EN menüde Guides, EN aramada rehberler; görseller Duruş ve Video İş Etüdü'nün İngilizce ekranlarından (sonuçlar Türkçe rehberlerle aynı: REBA 10, LI 1.84, WBGT 29.6); 92 sayfa, iç bağlantı kırık yok, 390/1350 px tarayıcı testi temiz. |
| **Test** | Derleme, iç bağlantı, sağlık listesi, proje durum kartları (`site-kontrolu.yml`) |
| **Demo** | https://ysfdurak.com/ |
| **Yayın** | Cloudflare Workers (`npm run deploy`) |
| **Bilinen sınır** | Proje durum kartları elle güncellenir; 120 günü geçen kart CI’ı durdurur. |
| **Sonraki adım** | Belirli bir iş yok; haftalık güncellik taramasında gözden geçirilir. |

Commit bilgisi bilerek bu tabloda yok: belge kendi commit'ini yazamaz; doğrulanan commit, CI çalıştırmasının özetinde görünür.
