<!-- bolum: Claude'un çalışma ortamı -->
### Bulunan hatalar deftere işin sonuna bırakıldı, kullanıcı hatırlattı
**Etiket:** proje=ysfdurak.com · tarih=2026-12-24 · ciddiyet=orta · bulan=kullanici · uygulanir=hepsi
**Nerede:** Kesit gezinme işi (24 Aralık 2026)
**Ne oldu:** Beş hata bulunup düzeltildi, dokuz PR açıldı ama deftere yazılmadı. Kullanıcıya "henüz yazmadım" dendi; o da kuralı hatırlatmak zorunda kaldı.
**Kök neden:** Beceri defteri "iş bitince" adımına koyuyordu. Defterin deposu oturuma eklenmemişti, eksik adım sona kaldı.
**Nasıl yakalandı:** Kullanıcı söyledi.
**Düzeltme:** Kayıtlar aynı gün yazıldı.
**Kural:** Hata bulunduğu anda kaydı açılır. Düzeltme PR'ı açılmadan defter kaydı hazır olur; defter deposu işin başında oturuma eklenir.
**Koruma:** Beceri metni (`proje-yasam-dongusu`) için değişiklik önerildi. Otomatik denetim yok: başka depodaki PR'ın bir hata düzeltmesi olup olmadığını makine güvenle ayıramıyor.
**Türdeş:** Yok.
**Anahtar:** hata defteri, bekletme, kural, oturum
