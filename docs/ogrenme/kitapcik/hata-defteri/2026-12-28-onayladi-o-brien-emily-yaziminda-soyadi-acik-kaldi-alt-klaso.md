<!-- bolum: Ürün ve iş mantığı -->
### "Onayladı, O'Brien, Emily" yazımında soyadı açık kaldı; alt klasörde ekran boştu
**Etiket:** proje=sirdas · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** sirdas `src/core.js` `exactName`; `tools/build.mjs`, `sw.js`, `KURULUM.md`
**Ne oldu:** Virgülden önceki büyük harfli iş sözü kişi adı sanıldı, gizli kişinin soyadı açık gitti; sürüm notu "bütünüyle gizlenir" diyordu. Ayrıca belgedeki IIS adımı alt klasöre kuruyordu, sayfa dosyalarını kökten istediği için hiçbir betik yüklenmiyordu.
**Kök neden:** Testler yalnız küçük harfli "onayladı," ile yazılmıştı. Kurulum belgesi hiç uygulanarak denenmemişti.
**Nasıl yakalandı:** Sürüm paketi denemesi.
**Düzeltme:** sirdas #74.
**Kural:** Sürüm notundaki kesin cümle, büyük ve küçük harfli yazımla denenmeden yazılmaz. Kurulum belgesindeki klasör adımı testte aynen uygulanır.
**Koruma:** `test/is-sozu-ters-ad.test.js`, `test/tarayici/alt_klasor_test.py` (CI). ortak: yok: öteki üç paket alt klasörde açılıyor.
**Denetimin bulduğu:** İlk düzeltme söz listesine dayanıyordu; listede olmayan 12 söz (Reddetti, Paraf, Attn) açık kaldı. Kural söze değil biçime bakacak şekilde değişti (soyadı + virgül + aynı kişinin ilk adı). Yolda "Kontrol Eden, Soyad, Ad" satırının tablo başlığı sanıldığı da görüldü. CSV okuyucusunun eski kopyası da yenilendi (2.4.0).
**Türdeş:** Kıyas, Teşvik ve Ölçü Eleği alt klasörde denendi, çalışıyor; öteki statik projelere bakılmadı.
**Anahtar:** isSozcugu, kesmeli soyadı, alt klasör, IIS, göreli adres, KURULUM
