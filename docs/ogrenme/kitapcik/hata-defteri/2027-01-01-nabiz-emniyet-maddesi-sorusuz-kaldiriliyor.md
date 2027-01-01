<!-- bolum: Ürün ve iş mantığı -->
### Nabız: emniyet maddesi ekrandan soru sorulmadan kaldırılıyor
**Etiket:** proje=nabiz · tarih=2027-01-01 · ciddiyet=orta · bulan=kor-test-saha · uygulanir=vps
**Nerede:** `web/app.js` › `tanimlarSayfasi` ("Kaldır"), `server/servis.js` › `kontrolTanimKaydet`
**Ne oldu:** Yönetici streç makinesinin tek emniyet maddesini (güvenlik bariyeri ve fotosel) "Kaldır" ve "Kaydet" ile listeden çıkardı. Uyarı gelmedi; o andan sonra operatöre bariyer sorulmuyordu.
**Kök neden:** Emniyet işaretinin onaysız kalkmaması kuralı yalnız Excel'den alma ve hazır listeye dönüş için yazılmıştı. Ekrandaki "Kaldır" açık istek sayıldığı için maddenin emniyet maddesi olduğuna bakılmıyor.
**Nasıl yakalandı:** Kullanıcının kör testi, istek kaydı.
**Düzeltme:** Henüz yok. Kör test sürerken programa yalnız acil düzeltme girer; sıradaki sürüme alınacak.
**Kural:** Bir emniyet kuralının onay kapısı, aynı sonuca giden bütün yollarda durur: ekran, dosya ve varsayılana dönüş.
**Koruma:** yok: düzeltmeyle birlikte emniyet maddesini ekrandan kaldırınca onay istendiğini deneyen test eklenecek.
**Türdeş:** `git grep -E "emniyet|kritik: ?true|zorunlu: ?true"`: ysfdurak.com@2ca93b9cee: 0 dosya eşleşti · pusula-is-takip@31cee8fae0: 0 dosya eşleşti · destek-merkezi@95b5b77901: 0 dosya eşleşti · diyalog-atolyesi@2ecc7c54a6: 0 dosya eşleşti · termin-olasiligi@ed9e8c8cc9: 0 dosya eşleşti · zimmet@6404e5b0d4: 5 dosya eşleşti (emniyet kemeri ekipman adı; ekrandan kaldırılan emniyet maddesi yok) · kalkan@32759aa76d: 3 dosya eşleşti (önlem türü ve örnek metni) · emanet@e890263feb: 0 dosya eşleşti · ariza-defteri@e4fb5140e0: 2 dosya eşleşti (sorgu sınırı açıklamaları) · nabiz-analiz@4d4fe7c132: 0 dosya eşleşti
**Anahtar:** Nabız, Tanımlar, emniyet maddesi, kaldır, onay, bariyer
