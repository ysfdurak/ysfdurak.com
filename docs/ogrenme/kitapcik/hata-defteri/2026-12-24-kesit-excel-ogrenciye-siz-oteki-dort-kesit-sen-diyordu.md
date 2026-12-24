<!-- bolum: Arayüz -->
### Kesit Excel öğrenciye "siz", öteki dört Kesit "sen" diyordu
**Etiket:** proje=kesit-excel · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-excel, `docs/icerik`, `docs/js`, `docs/motor`, `docs/index.html`, `mcp/*.mjs` (38 dosya, 1.600'den fazla sözcük) (24 Aralık 2026)
**Ne oldu:** Aynı sayfada "formülü yazın" ile "Önce kendi cevabını sesli söyle" yan yana duruyordu.
**Kök neden:** Hitap biçimi yazılı kural değildi. Ortak sözlük testi yalnız düğme adlarına bakıyordu, cümlelere bakmıyordu.
**Nasıl yakalandı:** Beş uygulama yan yana okunan denetimde.
**Düzeltme:** Bütün metin "sen" kipine çevrildi. "Taşırın" sözcüğü "taşır" olunca başka anlama geldiği için o 16 görev "taşırarak yaz" oldu.
**Kural:** Ailede hitap "sen"dir; yeni metin testten geçmeden girmez. Toplu sözcük çevirisinde kod parçaları (`size:`, `stack size`) ve eşsesli sözcükler ayrıca okunur.
**Koruma:** kesit-excel `tests/metin-dili.test.mjs` (CI'da `npm test`)
**Türdeş:** Aynı denetim öteki iki depoda koşuldu: kesit-istatistik temiz; kesit-powerbi'da `c29.js` (30 sözcük), `x_ileri3.js`, `mengine.js` düzeltildi, alıntı konuşmalar (mülakatçı, yönetici) bırakıldı. kesit-sql ve kesit-python taranmadı.
**Anahtar:** siz, sen, hitap, dil tutarlılığı, metin denetimi
