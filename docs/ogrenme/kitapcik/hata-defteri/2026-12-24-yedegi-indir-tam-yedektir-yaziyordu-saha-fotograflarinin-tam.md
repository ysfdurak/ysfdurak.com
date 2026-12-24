<!-- bolum: Belge ve içerik doğruluğu -->
### "Yedeği indir tam yedektir" yazıyordu, saha fotoğraflarının tam boyu yedekte yoktu
**Etiket:** proje=durus-ergonomi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** durus-ergonomi, Kayıtlar › Risk tablosu › Dışa / içe aktar açıklaması (`tools/i18n/source.html`, TR ve EN) (24 Aralık 2026)
**Ne oldu:** Ekran "tam yedektir" diyordu; aynı uygulamanın yardım sayfası saha fotoğraflarının tam boyunun yedeğe girmediğini yazıyordu. Bilgisayar değiştiren fotoğrafını kaybederdi.
**Kök neden:** Fotoğraflar büyük depoya taşınınca yedeğin kapsamı değişti, açıklama cümlesi değişmedi. İki metin birbirini denetlemiyordu.
**Nasıl yakalandı:** Portföy denetiminde yedek dosyasının içi ekrandaki cümleyle karşılaştırıldı.
**Düzeltme:** Cümle gerçeğe uyduruldu ve tam boyun yolu ("Bilgisayara aktar") yazıldı. Yedeğe tam boy eklemek ayrı karar, yapılmadı.
**Kural:** "Tam", "hepsi", "her zaman" gibi söz veren cümle, dosyanın içi açılarak doğrulanır.
**Koruma:** `durus-ergonomi` tools/e2e/arayuz-test.py › test_yardim_guncel` (iki dil).
**Türdeş:** Aynı deponun yardım ve veri notu metinleri okundu; başka "tam yedek" sözü yok.
**Anahtar:** yedek, tam yedek, saha fotoğrafı, ekran metni
