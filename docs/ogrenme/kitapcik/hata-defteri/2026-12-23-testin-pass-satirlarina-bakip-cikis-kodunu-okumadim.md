<!-- bolum: Claude'un çalışma ortamı -->
### Testin PASS satırlarına bakıp çıkış kodunu okumadım
**Etiket:** proje=kesit-istatistik · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** Kesit İstatistik `verify.cjs`, yerel koşu (23 Aralık 2026)
**Ne oldu:** Çıktıdaki PASS satırlarına bakıp testi geçti saydım. Betik ilk bölümlerden sonra hatayla duruyordu; şık sayısı üçten dörde çıkınca iki eski denetim kırılmıştı.
**Kök neden:** Çıktının sonu kesilerek okundu, çıkış kodu yazdırılmadı.
**Nasıl yakalandı:** PR açmadan önce bütün betikler çıkış koduyla yeniden koşuldu.
**Düzeltme:** `verify.cjs` yeni karıştırma işlevini yüklüyor ve dört şık bekliyor; çıkış kodu 0.
**Kural:** Test sonucu yalnız çıkış kodundan okunur. PASS satırı tek başına kanıt değildir.
**Koruma:** CI aynı betiği koşar ve çıkış koduna bakar; bu hâliyle PR kırmızı olurdu.
**Türdeş:** Bu turda değişen beş deponun bütün CI adımları çıkış koduyla yeniden koşuldu.
**Anahtar:** çıkış kodu, exit code, PASS, tail, verify, yalancı yeşil
