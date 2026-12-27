<!-- bolum: Ürün ve iş mantığı -->
### Dışarıda bırakılan kayıt, adımın çevrimde kaç kez yapıldığını da düşürdü
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** video-zaman-etudu, `Web/js/core.js` (`timesPerCycle`) ve `Core/Study.cs` (`times`)
**Ne oldu:** Çevrimde 3 kez yapılan adımın (3 × 2 sn) her çevrimde bir kaydı "ölçüm hatası" ya da "kayıp" işaretlenince adım 2 kez sayıldı; standart süre 10 yerine 8 sn çıktı (%20 eksik). Tek aykırı kayıtta 11 yerine 10,7 sn. Aykırı kayıtları toplu çıkaran düğme aynı yoldan standart süreyi sessizce düşürüyordu.
**Kök neden:** "Çevrimde kaç kez" sayısı, süre ortalamasıyla aynı süzülmüş listeden (yalnız geçerli kayıtlar) hesaplanıyordu. Kural yalnız bir kod yorumunda yazıyordu; iki sürümde (JS ve C#) aynı yazıldığı için eşdeğerlik testi de yakalamadı.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): 3 çevrim × (3 × 2 sn + 4 sn) kurgusunda elle hesap 10 sn; denetçinin 10 çevrimlik kendi kurgusunda elle hesap 11 sn.
**Düzeltme:** video-zaman-etudu #82: sayı, dışarıda bırakılanlar dahil süresi olan bütün kayıtlardan; süre ortalaması yalnız geçerli kayıtlardan. İki sürümde aynı; yardım metni "iş hiç yapılmadıysa kaydı silin" der. Ortak eşdeğerlik dosyasında 47 katkı değeri güncellendi, C# aynı değerleri Windows CI'da buldu.
**Kural:** Bir kaydı hesaptan çıkarmak, o kaydın beslediği her ölçüyü ayrı ayrı düşünmeyi gerektirir: süre ortalamasından çıkan gözlem, işin kaç kez yapıldığını (sıklık, adet) değiştirmez; sayı ile ortalama aynı süzülmüş listeden hesaplanmaz.
**Koruma:** video-zaman-etudu `Web/tests/v30.test.mjs` (CI: `windows.yml` içinde `npm test`) ve `Checks/ExtraChecks.cs` (CI: `dotnet run --project Checks/Checks.csproj`); ortak: yok: kural hesap mantığına özgü, metin taramasıyla yakalanmaz.
**Türdeş:** `Cycle` kümesi üzerinden bölme yapan öteki yerler (`cycleCount`, liste ekranındaki çevrim sayısı) arandı; yalnız bu iki yer aynı hatayı taşıyordu. Bir çevrimde adımın tek kaydı dışarıdaysa o çevrim artık paydada da sayılır (bilinen yan etki, PR'da yazılı).
**Anahtar:** frekans, çevrimde kaç kez, ölçüm hatası, kayıp, dışarıda bırakılan kayıt, aykırı kayıt, IQR, standart süre, timesPerCycle
