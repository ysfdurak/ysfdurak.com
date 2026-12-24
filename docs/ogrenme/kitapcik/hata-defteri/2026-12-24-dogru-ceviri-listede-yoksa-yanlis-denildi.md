<!-- bolum: Ürün ve iş mantığı -->
### Doğru çeviri listede yoksa "Yanlış" denildi
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ingilizce-ogrenme-atolyesi · `app.js` (`grCheck`, `qFb`) (24 Aralık 2026)
**Ne oldu:** "The film ended at 10." yanlış sayıldı, çünkü listede "ten" vardı. Listede olmayan doğru çeviriye "✗ Yanlış" dendi ve yalnız tek biçim gösterildi.
**Kök neden:** Uygulama "listede yok" ile "yanlış"ı aynı şey saydı. Rakamla yazılan sayı için kural, açık uçlu cevap denetiminde vardı ama dilbilgisi denetimine taşınmamıştı.
**Nasıl yakalandı:** Denetimde bilerek doğru 10 çeviri yazıldı.
**Düzeltme:** `grSayi` rakam ve yazıyı eşitler (yalnız çeviri sorusunda); ileti "Listemizdeki cevapla aynı değil" der ve kabul edilen bütün biçimleri gösterir. Uzun rakam artık "küçük yazım hatası" sayılmaz.
**Kural:** Kabul listesiyle çalışan denetim, eşleşme bulamayınca kesin "yanlış" demez; neyi kabul ettiğini gösterir.
**Koruma:** `ingilizce-ogrenme-atolyesi` tools/cevap-kontrol.mjs (CI: Kontroller)
**Türdeş:** `qFb`'yi kullanan bütün ekranlar (dilbilgisi, ünite, yazma, kalıp, kelime aileleri) aynı işlevden geçtiği için birlikte düzeldi. Listede olmayan doğru cevap hâlâ tekrar kuyruğuna düşüyor (açık karar).
**Anahtar:** çeviri, kabul listesi, rakam, yazıyla sayı, yanlış iletisi
