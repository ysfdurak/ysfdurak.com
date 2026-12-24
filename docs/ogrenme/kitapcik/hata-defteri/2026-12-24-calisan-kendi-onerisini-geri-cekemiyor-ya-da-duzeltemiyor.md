<!-- bolum: Ürün ve iş mantığı -->
### Çalışan kendi önerisini geri çekemiyor ya da düzeltemiyor
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen `lib/workflow.ts`, `lib/model.ts`, öneri ayrıntısı (24 Aralık 2026)
**Ne oldu:** Öneren, henüz kimse bakmamışken iptal isteyince "İptal yetkiniz yok" alıyordu; düzeltme yalnız revizyon istenirse açılıyordu.
**Kök neden:** İptal ve düzeltme yetkisi yalnız değerlendiren tarafa yazılmıştı; önerenin gönderdikten sonra vazgeçmesi akışta yoktu.
**Nasıl yakalandı:** Denetimde ilk kez gelen çalışan gözüyle önerisini geri almaya çalışıldı.
**Düzeltme:** `withdraw` ve `editOwn` işlemleri; ortak kural `ownerCanChange`. Kayıt silinmez, eski metin ve kim yaptığı geçmişte.
**Kural:** Kayıt açtıran her akışta "yanlış girdim" yolu da olur: karşı taraf işe başlayana kadar geri çek ve düzelt, sonrası kapalı.
**Koruma:** tests/geri-cek.test.ts
**Türdeş:** Denetim Emanet (çağrı) ve Nabız (etiket) için türdeş yazmıştı; o depolara bu işte bakılmadı.
**Anahtar:** geri çek, düzelt, öneren, ön değerlendirme, yetki
