<!-- bolum: Ürün ve iş mantığı -->
### Duran imlecin altında açılan sayfa, hiç dokunulmadan kişi sayılabiliyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-30 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** `sunucu/olcum/public/olcum.js` (`etkilesim`); ortak ölçümü kullanan bütün projeler
**Ne oldu:** "Hiç dokunmadan çıkan ziyaret sayılmaz" testi altı koşuda bir kırmızı oldu. 130 denemenin 4'ünde dokunulmayan sayfa açılış ve ekran kaydı gönderdi.
**Kök neden:** Tarayıcı, sayfa duran imlecin altında çizilince kendisi güvenilir (`isTrusted`) bir mousemove üretir. Kod her güvenilir olayı kişinin hareketi sayıyordu.
**Nasıl yakalandı:** Rastgele kırmızı test yeniden koşulup geçilmedi; olaylar sayfa yüklenirken kaydedilince 0,0 konumlu, hareketsiz mousemove göründü.
**Düzeltme:** İmlecin ekrandaki yeri önceki olaya göre değişmedikçe fare hareketi sayılmaz; ilk olay yalnız yeri öğretir (olcum.js 16).
**Kural:** `isTrusted` olayın kişiden geldiğini kanıtlamaz, yalnız betiğin üretmediğini gösterir. Rastgele kırmızı test yeniden koşularak geçilmez, tetikleyen olay kaydedilir.
**Koruma:** ortak: `sunucu/olcum/test/tarayici_acilis_test.py` "yeri değişmeyen imleç" denemesi (site kontrolü iş akışı, her PR'da); betik bütün projelere tek kaynaktan gider
**Türdeş:** Ortak betiği kullanan bütün projeler aynı düzeltmeyi alır.
**Anahtar:** mousemove, isTrusted, imleç, bot, dokunmadan çıkan, rastgele test, olcum.js 16
