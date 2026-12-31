<!-- bolum: Arayüz -->
### Açılış verisi gelmeden basılan düğme ekrana teknik İngilizce hata yazıyordu
**Etiket:** proje=butce-sapmasi-rapor-otomasyonu,ShiftFlow · tarih=2026-12-30 · ciddiyet=orta · bulan=hoyrat-test · uygulanir=hepsi
**Nerede:** butce-sapmasi-rapor-otomasyonu · `python/web/app.js` tıklama dinleyicisi; ShiftFlow · `web/app.js` `saveFlow`
**Ne oldu:** Bütçe açılırken menüye basan kullanıcı "Cannot read properties of undefined (reading 'custom')" bildirimi görüyordu; açılış isteği başarısız olursa her düğme bunu yazıyordu. ShiftFlow'un geliştirme sunucusunda arka plandaki akış kaydı bağlantı kopunca yakalanmayan hata veriyordu.
**Kök neden:** Menü HTML ile birlikte gelir, veri sonra; tıklama dinleyicisi verinin geldiğini varsayıyordu. ShiftFlow'da bütün komutlar hatayı yakalayan ortak yoldan geçerken arka plan kaydı doğrudan çağrılıyordu.
**Nasıl yakalandı:** Haftalık hoyrat testi 26 Aralık'ta yazdı; kırmızı koşu rapora girmediği için üç gün okunmadı.
**Düzeltme:** Veri yokken düğme "Veriler hazırlanıyor; birkaç saniye sonra yeniden deneyin." der, açılış başarısızsa "Veriler okunamadı. Sayfayı yenileyin." der. ShiftFlow'da arka plan kaydı kopmayı yutar, sonraki değişiklikte yeniden dener.
**Kural:** Düğme HTML'de veriden önce görünüyorsa dinleyicisi ilk satırda verinin geldiğine bakar. Kullanıcıya hata nesnesinin iletisi değil, ne yapacağını söyleyen cümle gösterilir.
**Koruma:** ortak: `sablonlar/ekran-testleri/hoyrat.py` maymun bölümü ("ekranda kalmış değer"); kırmızı kalan koşu artık `araclar/portfoy/sure.py` raporunda.
**Türdeş:** Rastgele kullanım testi bütün projelerde 29 Aralık'ta koştu; aynı ileti başka projede çıkmadı.
**Anahtar:** undefined, açılış, meta, tıklama, bildirim, arka plan kaydı
