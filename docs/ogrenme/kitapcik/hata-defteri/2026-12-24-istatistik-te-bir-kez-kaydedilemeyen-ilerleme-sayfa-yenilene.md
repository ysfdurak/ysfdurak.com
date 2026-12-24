<!-- bolum: Arayüz -->
### İstatistik'te bir kez kaydedilemeyen ilerleme, sayfa yenilenene kadar hiç kaydedilmiyordu
**Etiket:** proje=kesit-istatistik · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-istatistik `docs/app.js`, `save()` ve `storageError` (24 Aralık 2026)
**Ne oldu:** Depo bir an dolunca uyarı çıkıyor, sonra yer açılsa bile hiçbir cevap yazılmıyordu. Kullanıcı çalışmaya devam ediyor, sayfayı kapatınca hepsi gidiyordu.
**Kök neden:** `storageError` iki ayrı şeyi anlatıyordu: 'kayıt okunamadı, üstüne yazma' ve 'bu yazma başarısız oldu'. İkincisi de kaydı kilitliyordu.
**Nasıl yakalandı:** Kayıt ortak parçaya taşınırken eski kod okununca.
**Düzeltme:** Kilit yalnız okunamayan kayıt için. Başarısız yazma her seferinde yeniden denenir.
**Kural:** Geçici hata ile kalıcı kilit aynı değişkende tutulmaz.
**Koruma:** kesit-istatistik `tests/kayit_test.py` 4. ve 5. adım
**Türdeş:** Öteki dört Kesit'in kaydetmesi okundu: hiçbirinde böyle kilit yok; ortak parçada her kayıt yeniden dener.
**Anahtar:** kalıcı kilit, geçici hata, localStorage, sessiz kayıp
