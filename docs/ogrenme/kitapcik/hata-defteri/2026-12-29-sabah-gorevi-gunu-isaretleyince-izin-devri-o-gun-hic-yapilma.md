<!-- bolum: Sunucu, yük ve yayın -->
### Sabah görevi günü işaretleyince izin devri o gün hiç yapılmadı
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-29 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen · `app/api/notify/route.ts` run, `app/api/state/route.ts` (29 Aralık 2026)
**Ne oldu:** Önceden girilen izin günü geldiğinde izindeki kişinin açık işleri müdüre geçmedi. Yalnız sabah görevi (`NOTIFY_CRON_SECRET`) kurulu kurumda oluyordu; bugünden başlayan izinde ve demoda çalışıyordu.
**Kök neden:** Günlük işin iki parçası (hatırlatma, izin devri) tek "bugün yapıldı" işaretini paylaşıyordu ama iki çağırandan yalnız biri ikisini de yapıyordu. Sabah görevi işareti koyup devri atlıyor, ekran açılışı da işarete bakıp geçiyordu.
**Nasıl yakalandı:** Şirket kurulumu yerelde açılıp tarih kaydırılarak sabah görevi varken ve yokken karşılaştırıldı.
**Düzeltme:** Sabah görevi önce izin devrini, sonra hatırlatmaları yapar; gecikme e-postası da işi devralana gider.
**Kural:** Bir "bugün yapıldı" işaretini koyan her yol, işaretin kapsadığı bütün işleri yapar. Zamanlanmış iş, zamanlayıcı varken ve yokken ayrı ayrı denenir.
**Koruma:** ivme-oneri-kaizen `tests/kor-test-acil.integration.cjs` (ikinci bölüm). ortak: yok: işaretin hangi işleri kapsadığı projeye özgü.
**Türdeş:** Ayrıca taranmadı; günlük işi iki yerden çağrılan başka proje bilinmiyor.
**Anahtar:** günlük iş, cron, izin, devir, kv daily, işaret
