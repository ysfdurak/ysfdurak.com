<!-- bolum: Arayüz -->
### Excel eklentisinde her kitabın bölmesi ayrıydı, maske geri açılamıyordu
**Etiket:** proje=sirdas · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Sırdaş Excel eklentisi 1.3.6 (23 Aralık 2026)
**Ne oldu:** Maskeleme yeni bir kitap açıyordu. O kitabın eklenti bölmesinde anahtar yoktu, yani maskeli dosya açıldığı yerde geri açılamıyordu.
**Kök neden:** Excel her kitap için bölmeyi ayrı bir sayfa olarak açar; anahtar yalnız ilk bölmenin belleğindeydi. Test tek bölmeyle yapılıyordu.
**Nasıl yakalandı:** Eklenti ilk kez gerçek Excel'de, 22.479 satırlık İzmir verisiyle denenince.
**Düzeltme:** Açık bölmeler anahtarı kendi aralarında aktarıyor; anahtar diske yazılmıyor (sirdas #58, 1.3.8). Aynı bilgisayarda yeniden denendi: bütün satırlar geri açıldı, etiket kalmadı.
**Kural:** Excel eklentisi iki kitap ve iki bölmeyle denenir. Bir kitapta üretilip ötekinde kullanılacak bilgi bölmenin belleğinde bırakılmaz.
**Koruma:** `sirdas/test/eklenti/iki_bolme_test.py`: iki bölme açar, birinde maskeler, ötekinde geri açar.
**Türdeş:** Office bölmesi kullanan başka proje yok (Otopano ve Bütçe makroları VBA).
**Anahtar:** Office eklentisi, görev bölmesi, anahtar, geri açma, iki kitap, BroadcastChannel
