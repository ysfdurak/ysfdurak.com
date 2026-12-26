<!-- bolum: Ürün ve iş mantığı -->
### Envanterde olmayan cihaz numarası kişinin seçtiği modeli sessizce siliyordu
**Etiket:** proje=emanet · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=vps, worker
**Nerede:** `web/app.js` (`cihazBak`)
**Ne oldu:** Çağrı formunda model seçip envanterde olmayan bir cihaz numarası yazınca model ekranda seçili duruyor ama çağrıyla gitmiyordu.
**Kök neden:** Envanterden gelen modeli temizleyen satır, modelin nereden geldiğine bakmadan cevabı siliyordu.
**Nasıl yakalandı:** Çift çağrı hatasında iki isteğin içeriği karşılaştırılınca.
**Düzeltme:** emanet#107: envanter modeli kalkınca kişinin kendi seçimi geri gelir.
**Kural:** Kendiliğinden doldurulan alan kaynağını hatırlar; temizlerken yalnız kendi yazdığını siler.
**Koruma:** emanet `tests/test_ekran_yarisi.py::test_envanterde_olmayan_cihaz_secilen_modeli_silmez`.
**Türdeş:** Aynı formdaki yer alanı yalnız boşken doluyor, silinmiyor.
**Anahtar:** otomatik doldurma, sessiz kayıp, form, cihaz, model, emanet
