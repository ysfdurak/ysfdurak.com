<!-- bolum: Arayüz -->
### Cihaz deposu doluyken ilerleme uyarısız kayboluyordu
**Etiket:** proje=unite-atolyesi,ingilizce-ogrenme-atolyesi,nabiz,diyalog-atolyesi · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Çözülen sorular, kelime ilerlemesi, bağlantısız kontrol kuyruğu, oturum skoru (24 Aralık 2026)
**Ne oldu:** Tarayıcı deposu dolu ya da kapalıyken yazma hatası yutuluyordu. En kötüsü Nabız'daydı: ekran "kontrol telefonda saklandı" deyip taslağı siliyordu, kayıt hiç saklanmamıştı.
**Kök neden:** localStorage yazımı try/catch ile sarılmış, sonucu kimseye söylenmemişti. "Sayfa çökmesin" diye yutulan hata kullanıcının işini de yutuyordu.
**Nasıl yakalandı:** Denetim deneyi: depo gerçekten doldurulup soru çözüldü, sayfa yeniden açıldı.
**Düzeltme:** Yazma sonucu okunur. İlerleme kaybolacaksa kapatılana kadar duran uyarı çıkar; Nabız formu açık bırakır ve "saklanamadı" der.
**Kural:** Kullanıcının emeğini yazan her kayıt sonucunu döndürür; "saklandı" cümlesi ancak yazma başarılıysa kurulur. Tema, süzgeç gibi tercih yazımları sessiz kalabilir.
**Koruma:** Dört depoda depoyu gerçekten dolduran tarayıcı testi (CI).
**Türdeş:** Kesit Excel ve İstatistik D paketinde düzeldi. Kesit vaka sayfalarının adım işareti ve WDL 3B yerleşimi hâlâ sessiz; kaybolan şey tek işaret, sıraya yazıldı.
**Anahtar:** localStorage, dolu depo, kuyruk, ilerleme kaybı, saklandı
