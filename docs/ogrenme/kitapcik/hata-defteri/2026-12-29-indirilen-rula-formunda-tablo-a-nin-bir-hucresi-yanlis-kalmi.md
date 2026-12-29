<!-- bolum: Belge ve içerik doğruluğu -->
### İndirilen RULA formunda Tablo A'nın bir hücresi yanlış kalmıştı (tekrar)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-29 · ciddiyet=yuksek · bulan=claude · uygulanir=statik
**Nerede:** ysfdurak.com `scripts/veri/ergo-tablolar.json`, `public/dosya/rula-formu.*`, `public/dosya/rula-worksheet.*`
**Ne oldu:** Üst kol 2, ön kol 1, bilek 3, dönüş 2 için form 4 yerine 3 yazıyordu (PDF'te basılı, Excel'de hesapta). Bu duruşta puan bir eksik çıkabiliyordu.
**Kök neden:** Aynı hücre uygulamada 23 Aralık'ta düzeltildi; kaydın Türdeş satırına "sitedeki sayfalar taranmadı" yazılıp bırakıldı. Formlar Duruş'tan üretildiği hâlde yeniden üretilmedi, formun testi de yanlış tabloyu taşıyan kendi dosyasıyla karşılaştırıyordu.
**Nasıl yakalandı:** Isı formu için bütün formlar yeniden üretilince RULA formu da farklı çıktı ve test kırmızı oldu.
**Düzeltme:** Tablo ve dört dosya düzeltildi; boş formun başlığına düşen "İŞ TÜRÜ SEÇİLMEDİ" satırı da kaldırıldı.
**Kural:** Türdeş satırında "taranmadı" yazan kayıt kapanmaz. Uygulamadan üretilen belge, uygulamanın tablosu değişince aynı işte yeniden üretilir.
**Koruma:** `scripts/test_rehber_formlari.py` (`test_rula_tablolari_yayindakiyle_ayni`, CI): formun üç RULA tablosu yayımlanmış tabloyla hücre hücre karşılaştırılır. ortak: yok: tablo yalnız bu formda.
**Türdeş:** Öteki formlar yeniden üretilip eskisiyle karşılaştırıldı: REBA, OWAS, ROSA, KIM, NIOSH, gürültü ve aydınlatma aynı. Sitede REBA dışında puan tablosu taşıyan hesaplayıcı yok.
**Anahtar:** RULA, Tablo A, form, Excel, PDF, türdeş, ergo-tablolar
