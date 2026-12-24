<!-- bolum: Belge ve içerik doğruluğu -->
### README aynı sayfada hem "Arayüz Türkçedir" hem "Türkçe ve İngilizce" diyordu
**Etiket:** proje=zimmet · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** zimmet · `README.md` (24 Aralık 2026)
**Ne oldu:** İngilizce sürüm giriş cümlesinden anlaşılmıyordu.
**Kök neden:** İngilizce eklenince yeni bölüm yazıldı, giriş cümlesi okunmadı.
**Nasıl yakalandı:** 24 Aralık 2026 denetimi.
**Düzeltme:** Giriş cümlesi düzeldi. DURUM'daki eski satırlar daha önce düzelmişti.
**Kural:** Yeni özellikte eski cümle aranır: "yalnız", "Türkçedir", "yok".
**Koruma:** zimmet `tests/kalan-24.test.js`
**Türdeş:** emanet EM-07.
**Anahtar:** README, çelişki, İngilizce sürüm
