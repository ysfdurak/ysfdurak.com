<!-- bolum: Sunucu, yük ve yayın -->
### İstatistik arşivi Actions dakika kotasına takılıp sessizce koşmadı
**Etiket:** proje=ysfdurak.com · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** gizli `ysfdurak/istatistik` deposundaki `arsiv.yml` (şablon: `sablonlar/istatistik/arsiv.yml`); `sunucu/tetik/takvim.txt`
**Ne oldu:** 23 Aralık'ın arşivi iki denemede de (01:43 UTC yedek, 21:45 UTC sunucu tetiklemesi) hiç başlamadı. İş 3 saniyede şu notla reddedildi: "recent account payments have failed or your spending limit needs to be increased". Günlük oluşmadığı için ilk bakışta neden görünmedi; telefona da bir şey gelmedi.
**Kök neden:** Gizli depolardaki Actions dakikaları ücretsiz kotadan, kota bitince ödemeden düşüyor. Hesabın ödemesi ya da harcama sınırı izin vermeyince gizli depodaki her iş başlamadan düşüyor. Tetikçi yalnız "başlatma isteği reddedildi mi" diye bakıyor; istek kabul edilip iş GitHub tarafında düşünce haber yok.
**Nasıl yakalandı:** Kullanıcının istediği gecelik karşılaştırma için koşuya bakıldı; iş adımlarının açıklamasında (annotation) ödeme notu okundu.
**Düzeltme:** Gece arşivi sunucuya taşındı: `sunucu/istatistik/ysf-istatistik.sh` (systemd zamanlayıcısı, 21:43 ve 01:43 UTC, `Persistent`). Okuma salt okunur GitHub anahtarıyla, depoya yazma yalnız istatistik deposuna yazabilen dağıtım anahtarıyla (SSH). Düşen, 45 dakikayı aşan ya da depoya gönderilemeyen koşu nöbetçinin ntfy konusuna bildiriliyor. Actions iş akışı yalnız elle yedek olarak kaldı (cron kaldırıldı); takvimden satır silindi.
**Kural:** Gizli depoda düzenli iş (gece koşusu) Actions'a bırakılmaz: ya açık depoda ya sunucuda koşar. Düzenli bir işin düşüşü telefona gelmeli; "başlatıldı" "bitti" demek değildir.
**Koruma:** `sunucu/test/istatistik.test.sh` (yazma, sınır, eksik toplama, herkese açık depo, gönderilemeyen arşiv, süre aşımı, eksik anahtar; CI'da) ve `sunucu/tetik/test_tetik.py` › `test_istatistik_arsivi_actions_zamanlayicisinda_degil`.
**Türdeş:** `unite-atolyesi` (gizli: gece-deneme, hoyrat, aylık durum) aynı nedenle başlamıyor olabilir; tarayıcı ajanı içerdiği için sunucuya taşınamaz, ödeme tarafı düzelene ya da depo açılana dek bekler. `scripts/is-izleme.mjs` üst üste kırmızıyı raporluyor ama gizli depolar için `IZLEME_TOKEN` gerekiyor.
**Anahtar:** GitHub Actions, gizli depo, dakika kotası, harcama sınırı, istatistik arşivi, systemd timer
