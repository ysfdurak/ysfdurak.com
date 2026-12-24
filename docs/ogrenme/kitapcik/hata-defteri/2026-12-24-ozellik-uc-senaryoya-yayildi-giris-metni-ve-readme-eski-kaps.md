<!-- bolum: Belge ve içerik doğruluğu -->
### Özellik üç senaryoya yayıldı, giriş metni ve README eski kapsamı anlatmaya devam etti
**Etiket:** proje=sentetik-veri-atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sentetik-veri-atolyesi, `web/index.html`, `web/js/i18n.js` (`lead`), `README.md` (24 Aralık 2026)
**Ne oldu:** Uluslararası veri 0.5.0'da depo ve İK'ya da eklendi; giriş cümlesi ve paylaşım açıklaması on gün "yalnız e-ticarette" dedi. README'nin İngilizcesi "Turkey-specific" diye başlıyordu ve 77 test varken "65 test" yazıyordu.
**Kök neden:** İddia testi sayıları (tablo, hata türü, diyalekt) denetliyordu, kapsam cümlesini ve test sayısını denetlemiyordu. Test sayısı her değişiklikte eskiyen bir rakam.
**Nasıl yakalandı:** Denetimde giriş metni ile uygulamanın yaptığı karşılaştırıldı.
**Düzeltme:** Metinler güncellendi. README'den test sayısı kaldırıldı. Kapsam cümlesi koddaki senaryo listesine bağlandı.
**Kural:** Bir özelliğin kapsamı genişleyince onu sınırlayan cümle ("yalnız …", "… için") her yüzde aranır: giriş metni, paylaşım açıklaması, README'nin iki dili, MCP açıklaması. Kendiliğinden eskiyen sayı (test sayısı) tanıtım metnine yazılmaz.
**Koruma:** `tests/iddia.test.mjs` ("SNT-03" testi, CI'da)
**Türdeş:** Aynı depoda `og:description` ve `mcp/package.json` açıklaması da eskiydi, düzeltildi. README'de test sayısı: tesvik-laboratuvari düzeltildi (aynı turda); kiyas, measure-sieve ve sorgu-haritasi README'lerinde sayı yok. Sırdaş'ın README'si bu turda düzeltilmedi (başka ağaç).
**Anahtar:** giriş metni, kapsam, README, test sayısı, iddia = kod
