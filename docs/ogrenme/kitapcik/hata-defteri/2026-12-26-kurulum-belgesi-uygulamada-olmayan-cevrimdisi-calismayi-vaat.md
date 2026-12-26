<!-- bolum: Belge ve içerik doğruluğu -->
### Kurulum belgesi uygulamada olmayan çevrimdışı çalışmayı vaat ediyordu
**Etiket:** proje=measure-sieve · tarih=2026-12-26 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** measure-sieve, kiyas, tesvik-laboratuvari, sentetik-veri-atolyesi · `KURULUM.md`; kaynağı `sablonlar/kurulum-kiti/statik/KURULUM.md` (26 Aralık 2026)
**Ne oldu:** Dört projenin kurum kurulum belgesinde "HTTPS gerekir: uygulama telefona kurulabilir (PWA) ve çevrimdışı çalışır" yazıyordu. Dördünde de service worker ve uygulama bildirimi yoktu; uygulama kurulamıyor ve internetsiz açılmıyordu. Belgeye güvenen bir BT birimi, olmayan bir özellik için HTTPS kurar ve kullanıcılarına yanlış bilgi verirdi.
**Kök neden:** Cümle ortak şablonda koşulsuz duruyordu. Şablon ilk kez çevrimdışı çalışan bir proje için yazıldı, sonra olmayan projelere de aynen kopyalandı. Belgenin iddiasını paketin içeriğiyle karşılaştıran bir denetim yoktu.
**Nasıl yakalandı:** "Kendi bilgisayarında çalıştır" kapısı için depolarda uygulama bildirimi ve service worker arandı; Ölçü Eleği'nde ikisi de yokken belgede iddia görüldü. Aynı cümle bütün statik projelerde arandı: on bir depodan dördünde iddia var, özellik yok.
**Düzeltme:** Ölçü Eleği'nde özellik eklendi (measure-sieve #58), iddia doğru oldu. Şablona koşul notu düştü. Kıyas, Teşvik ve Sentetik Veri'de belge düzeltmesi türdeş iş olarak açıldı.
**Kural:** Kurulum ya da tanıtım belgesi bir yetenek söylüyorsa (kurulabilir, çevrimdışı çalışır, şu dosyayı okur) o yeteneğin pakette karşılığı denetlenir; şablondaki özellik cümleleri koşulludur.
**Koruma:** `araclar/kurulum/statik_paket.py` içinde `cevrimdisi_iddiasi`: belge kurulabilir ya da çevrimdışı diyorsa pakette `sw.js` ve `.webmanifest` yoksa paket çıkmaz (`araclar/kurulum/test_statik_paket.py`, `CevrimdisiIddiasi`, 4 test). Ortak: bütün statik projelerin kiti `statik-kurulum-kiti.yml` ile bu betikten geçer.
**Türdeş:** Sırdaş, Duruş, İngilizce Atölyesi ve Kıvılcım'da özellik var, iddia doğru. Termin Olasılığı ve Sorgu Haritası'nın belgesinde iddia yoktu. Denetim yalnız çevrimdışı ve kurulabilirlik cümlelerine bakar; belgelerdeki öteki yetenek cümleleri (dosya türleri, tarayıcı desteği) taranmadı.
**Anahtar:** kurulum belgesi, şablon, PWA, service worker, çevrimdışı, vaat, kurum kiti, belge ile ürün uyumu
