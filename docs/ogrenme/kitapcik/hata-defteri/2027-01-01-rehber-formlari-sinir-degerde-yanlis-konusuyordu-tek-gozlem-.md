<!-- bolum: Ürün ve iş mantığı -->
### Rehber formları sınır değerde yanlış konuşuyordu: tek gözlem, 0 ölçüm
**Etiket:** proje=ysfdurak.com · tarih=2027-01-01 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=statik
**Nerede:** ysfdurak.com `scripts/rehber_formlari_etut.py`, `scripts/bos_formlar_ek.js`
**Ne oldu:** İş örneklemesi formu tek gözlemde pay %100, aralık %100-%100, "gereken gözlem 0" yazdı. Atlanan adıma yazılan 0 ölçüm ve 0 süre #SAYI/0! verdi.
**Kök neden:** p×(1−p) formülü pay 0 ya da 1 iken 0 verir, küçük örneklem ayrılmamıştı. Boş hücre denetlenmiş, 0 değer denetlenmemişti.
**Nasıl yakalandı:** İleri hoyrat turu (31 Aralık 2026); testi yapmayan ikinci ajan yeniden üretti.
**Düzeltme:** ysfdurak.com#897: 30 gözlemden önce "Henüz erken", pay %0 ya da %100 iken üçler kuralı; payda 0 ise hücre boş kalır.
**Kural:** İstatistik formu 0, 1, 3 gözlem ve tek kategoriyle, bölme yapan her form hücresi boş ve 0 ile denenir.
**Koruma:** `scripts/test_rehber_formlari.py` (CI, LibreOffice)
**Türdeş:** yok: hücre formüllü boş form dağıtan tek yer rehber sayfaları; Duruş'un formları aynı üreticiden geçer ve aynı işte yenilendi
**Anahtar:** iş örneklemesi, gereken gözlem, #SAYI/0!, üçler kuralı, form, zaman etüdü
