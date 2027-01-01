<!-- bolum: Ürün ve iş mantığı -->
### Düzeltilen eski çağrının geçmişine yanlış neden yazıldı
**Etiket:** proje=emanet · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=vps,worker
**Nerede:** emanet/usta.py `onaysizlari_kapat`
**Ne oldu:** Açan çözüldüğünü onaylamışken geçmişe "3 gün içinde cevap vermedi" yazıldı. Denetimde bulundu; yayımlanmadı.
**Kök neden:** Bozuk kaydı onaran yol, olağan kapanışın açıklamasını kullandı.
**Nasıl yakalandı:** Düzeltmeyi yazmayan ikinci göz, yayına çıkmadan buldu.
**Düzeltme:** emanet#122: onarılan kayda "aşaması düzeltildi" yazılır.
**Kural:** Veri onarımı geçmişe kendi nedeniyle yazılır; olağan akışın cümlesi kullanılmaz.
**Koruma:** `emanet/tests/test_kalan_ocak.py`
**Türdeş:** yok: bozuk kaydı onaran gecelik iş yalnız Emanet'te ve hata yayına çıkmadı
**Anahtar:** geçmiş kaydı, onarım, açıklama
