<!-- bolum: Belge ve içerik doğruluğu -->
### "Kalıplı biçimlerin %100'ü yakalanıyor" ölçümü kuralın kendi biçimlerinden üretilmişti
**Etiket:** proje=sirdas · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** sirdas, `test/pii/`, `docs/PII_OLCUM.md`, README "Sınırlar" (24 Aralık 2026)
**Ne oldu:** README "kalıplı biçimlerin hepsini, zor biçimlerin %94'ünü yakalar" diyordu. İnsanların formda yazdığı biçimlerde oran %86; denetimin elle yazdığı 46 satırda %74.
**Kök neden:** Ölçüm setini kuralı yazan aynı kalıplarla üretmek. 1.3.10'da eklenen saha satırları da "zor" grubuna karışmıştı ve yalnız kapanmış açıklardan oluşuyordu, oranı yukarı çekiyordu.
**Nasıl yakalandı:** Test uzmanı gözü: kurala bakmadan elle yazılan liste kuralla karşılaştırıldı.
**Düzeltme:** Üçüncü grup "saha" (86 satır); kuralın bugün kaçırdığı yazılışlar bilerek içeride. README üç oranı ve kullanıcının hangisine bakması gerektiğini yazar. 1.3.11.
**Kural:** Bir kuralın başarı oranı, kuralı yazanın ürettiği örnekle söylenmez. Kaçan örnek setten silinmez.
**Koruma:** `test/pii-olcum.test.js` (saha eşiği; README ve belgedeki oranlar ölçümle aynı mı)
**Türdeş:** README, PII_OLCUM.md, PROJE.md tarandı. Öteki depolardaki ölçüm setlerine bakılmadı.
**Anahtar:** ölçüm seti, recall, kişisel veri, döngüsel test, aşırı güven
