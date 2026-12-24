<!-- bolum: Ürün ve iş mantığı -->
### Planı başka araçta duran kişinin dosyası kapıdan dönüyor
**Etiket:** proje=termin-olasiligi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** termin-olasiligi `src/cekirdek/ice-aktar.ts`, `src/cekirdek/ms-project.ts` (24 Aralık 2026)
**Ne oldu:** MS Project listesi (Duration, `1FS+2 days`) "Eksik zorunlu sütun: İyimser, Olası, Kötümser" iletisiyle reddediliyordu. Süre sütunu hiç okunmuyor, bekleme süreli öncül "böyle bir iş yok" sayılıyordu.
**Kök neden:** İçe aktarma yalnız kendi şablonuna ve Pusula'nın çıktısına göre yazılmıştı. Hedef kullanıcının planı bugün nerede tuttuğu sorulmamıştı.
**Nasıl yakalandı:** Portföy denetiminde MS Project sütunlarıyla hazırlanmış bir dosya yüklenince.
**Düzeltme:** Tek süre "olası" sayılır, aralık kullanıcıya gösterilip sorulur. Bekleme sabit süreli iş olur, karşılığı olmayan bağ türü adıyla söylenir. Özet satırları iş sayılmaz.
**Kural:** İçe aktarmada kendi şablonundan önce sektörde yaygın aracın çıktısı denenir. Dosyada olmayan değer önerilirse varsayım ekranda yazar ve değiştirilebilir. Hiyerarşili listede özet satırının iki kez sayılıp sayılmadığına bakılır.
**Koruma:** tests/ms-project.test.ts, tests/e2e/gezinti.py, tests/sunucu.test.ts
**Türdeş:** Başka depoda MS Project ya da benzeri plan dosyası alan ekran arandı mı: hayır, bakılmadı.
**Anahtar:** MS Project, içe aktarma, Duration, öncül, FS+2, lag, özet satırı, outline level
