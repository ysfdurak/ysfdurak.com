<!-- bolum: Belge ve içerik doğruluğu -->
### Yardım metni olmayan düğmeyi anlatıyordu
**Etiket:** proje=durus-ergonomi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** durus-ergonomi, Nasıl çalışır? (`HELP`) (24 Aralık 2026)
**Ne oldu:** 2.0.0'da kaldırılan "JSON kopyala" düğmesi yardımda duruyordu. (Bulgudaki ikinci cümle, tam karenin saklanmadığı bilgisi, 2.0.16'da düzelmişti.)
**Kök neden:** Düğme kaldırılırken yardım metninde aranmadı.
**Nasıl yakalandı:** Portföy denetimi. Yeni sınama eski metinde kırmızı: "olmayan: ['JSON kopyala']".
**Düzeltme:** Cümle iki dilde çıkarıldı.
**Kural:** Düğme ya da alan kaldırılınca adı bütün metinlerde aranır; yardımda tırnak içinde geçen ad ekranda bulunmak zorundadır.
**Koruma:** `durus-ergonomi` tools/e2e/arayuz-test.py › test_yardim_guncel`: yardımdaki 54 adı ekran metninde arar.
**Türdeş:** Aynı sınama yardımın tamamını tarar; başka eksik ad çıkmadı.
**Anahtar:** yardım, kaldırılan düğme, eskimiş metin
