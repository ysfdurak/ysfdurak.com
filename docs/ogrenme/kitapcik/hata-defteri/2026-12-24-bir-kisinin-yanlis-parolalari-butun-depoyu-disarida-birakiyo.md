<!-- bolum: Güvenlik ve gizlilik -->
### Bir kişinin yanlış parolaları bütün depoyu dışarıda bırakıyordu (tekrar)
**Etiket:** proje=zimmet,emanet · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Zimmet /api/giris, Emanet /api/oturum (24 Aralık 2026)
**Ne oldu:** Aynı ağdan 10 (Emanet'te 20) yanlış denemeden sonra doğru parolayla giren amir ve yöneticiler de reddediliyordu. Kalkan'da 19 Aralık'ta düzeltilmişti.
**Kök neden:** Düzeltme yalnız bulunduğu depoda kaldı; türdeş tarama yapılmadı.
**Nasıl yakalandı:** Kalkan ile Zimmet giriş kodu yan yana okununca.
**Düzeltme:** Hesap başına 10 yanlış / 15 dakika. Ağ sınırı yalnız yanlışı durdurur, doğru parola girer. Kilitlenme denetime yazılır (Zimmet).
**Kural:** Depoda herkes aynı dış adresten çıkar: ağ sınırı doğru parolayı asla durdurmaz.
**Koruma:** `zimmet` tests/denetim-24.test.js, `emanet` tests/test_giris_siniri.py.
**Türdeş:** Kalkan, Nabız, Destek ve Pusula doğru.
**Anahtar:** giriş kilidi, NAT, hesap kilidi, 429
