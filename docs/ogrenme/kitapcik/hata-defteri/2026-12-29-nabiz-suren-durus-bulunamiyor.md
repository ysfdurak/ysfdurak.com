<!-- bolum: Arayüz -->
### Nabız: başlatılan duruşun durumu ve bitirme yeri bulunamıyor
**Etiket:** proje=nabiz · tarih=2026-12-29 · ciddiyet=orta · bulan=kor-test-saha · uygulanir=vps
**Nerede:** `web/app.js` › ekipman kartı (`durusSatiri`), Etiketler, Kayıp ve Bakım ekranları
**Ne oldu:** Teknisyen duruş başlattı, sonra ne durumda olduğunu ve nereden bitireceğini bulamadı. Etiketler, Kayıp ve Bakım ekranlarını gezdi. Hiçbir ekranda arama alanı yok, "Bana atanan" listesi de boştu.
**Kök neden:** Süren duruş yalnız ekipman kartında, kontrollerin ve kapanan etiketlerin altında duruyor. Kaydı başlatan kişiyi ona geri götüren bir liste ya da kısa yol düşünülmemiş; "yapılacak iş" yalnız etiketten ibaret sayılmış.
**Nasıl yakalandı:** Kullanıcının kör testi (teknisyen rolü); aynı arayış operatör rolünde de görülmüştü.
**Düzeltme:** Henüz yok. Kör test sürerken programa yalnız acil düzeltme girer; sıradaki sürüme alınacak.
**Kural:** Kullanıcının başlattığı ve bitirmesi beklenen her kayıt, açık kaldığı sürece ana ekranında görünür ve tek dokunuşla bitirme yerine götürür.
**Koruma:** yok: düzeltmeyle birlikte süren duruşun ilk ekranda göründüğünü ve bitirme formuna götürdüğünü deneyen ekran testi eklenecek.
**Türdeş:** Başlatılıp sonra bitirilen kaydı olan öteki projeler (Arıza Defteri, İş Etüdü) düzeltmeyle birlikte aranacak.
**Anahtar:** Nabız, duruş, bitir, bulunabilirlik, arama, bana atanan, yapılacak iş
