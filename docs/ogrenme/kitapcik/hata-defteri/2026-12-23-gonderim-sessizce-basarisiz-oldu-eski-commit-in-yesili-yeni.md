<!-- bolum: Claude'un çalışma ortamı -->
### Gönderim sessizce başarısız oldu, eski commit'in yeşili yeni sanıldı
**Etiket:** proje=ingilizce-ogrenme-atolyesi, aday_atolyesi, ysfdurak.com · tarih=2026-12-23 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Claude'un çalışma ortamı, üç PR (23 Aralık 2026)
**Ne oldu:** Üç depoda son düzeltmeler GitHub'a hiç gitmedi. PR'lar eski commit'in testiyle yeşil görünüyordu; kullanıcıya “testleri geçti” denip birleştirme onayı istendi. Birleştirilseydi eski içerik yayına çıkacaktı. Doğru commit gönderilince İngilizce'nin testi kırmızı çıktı (önbellek adı artırılmamıştı).
**Kök neden:** Dalın takip ettiği uzak dal `origin/main` idi, `git push` bu yüzden reddetti. Komut `git push -q | tail -1` diye yazıldığı için çıkış kodu kayboldu, hatanın yalnız boş son satırı göründü.
**Nasıl yakalandı:** Birleştirmeden önce PR'ın son commit'i yerel kopyayla karşılaştırıldı.
**Düzeltme:** Üç dal açık adla gönderildi, testler yeniden koştu, sonra birleştirildi.
**Kural:** Gönderim `git push origin HEAD:refs/heads/<dal>` ile yapılır, çıktısı kesilmez. “Testler geçti” demeden önce PR'ın son commit'i yerel son commit ile karşılaştırılır.
**Koruma:** Otomatik değil: hata depoda değil Claude'un geçici ortamında oluyor, CI gönderilmeyen commit'i göremez. Birleştirme öncesi commit karşılaştırması elle yapılır.
**Türdeş:** Aynı gün açılan dört Kesit PR'ı karşılaştırıldı, hepsinde yerel ve uzak commit aynıydı.
**Anahtar:** git push, upstream, çıkış kodu, tail, eski commit, CI yeşil
