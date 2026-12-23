<!-- bolum: Güvenlik ve gizlilik -->
### Yönetici ayrılınca yönetim devredilemiyordu
**Etiket:** proje=aday_atolyesi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Aday Atölyesi roller ve PILOT_OWNER_EMAIL (24 Aralık 2026)
**Ne oldu:** İkinci yönetici atanamıyor, ayar değişse de daha önce giren kişi yönetici olmuyordu. Çözüm veritabanına elle yazmaktı.
**Kök neden:** Sahip e-postası yalnız ilk kayıtta okunuyordu; "yönetici ayrıldı" senaryosu kurulum kılavuzunda yoktu.
**Nasıl yakalandı:** Kurum BT'si gözüyle okuma.
**Düzeltme:** Yönetici yönetici atar; ayar her girişte denetlenir; son yönetici düşürülemez.
**Kural:** Kurulum ayarıyla verilen yetki her girişte denetlenir ve kılavuzda "kişi ayrılırsa" adımı bulunur.
**Koruma:** `aday_atolyesi` tests/check-yonetici-devri.mjs.
**Türdeş:** İvme ve Emanet'te birden çok yönetici var.
**Anahtar:** yönetici devri, ilk yönetici, son yönetici
