<!-- bolum: Claude'un çalışma ortamı -->
### Kayda yazdığımız indirme raporda yine yeni organik göründü
**Etiket:** proje=ysfdurak.com · tarih=2026-12-30 · ciddiyet=dusuk · bulan=kullanici · uygulanir=claude-ortami
**Nerede:** `araclar/istatistik/arsiv.py` › `yeni_organik`, gece raporunun “Son kayıttan beri organik sayılan indirmeler” tablosu
**Ne oldu:** 29 Aralık raporu Video İş Etüdü 2.9.0 için “organik +1” yazdı. İndirme bizim Windows denememizdi ve kayıtta vardı; toplam sütunu doğruydu (11). Claude tabloya bakıp kullanıcıya “yeni organik indirme” dedi ve kaynağını kullanıcıya sordu.
**Kök neden:** Dünün organiği hesaplanırken bugünkü kendi indirmemiz de dünden düşülüyordu. Dosyanın eski organik indirmesi varsa dün bir eksik, bugün doğru çıkıyor ve aradaki fark artış sanılıyordu. Var olan test, dosyanın organiği sıfırken baktığı için görmedi.
**Nasıl yakalandı:** Kullanıcı “bilgisayarı takip eden sensin, senin biliyor olman gerek” dedi; deneme sohbeti, bilgisayardaki dosyalar ve kayıt karşılaştırıldı.
**Düzeltme:** Önceki güne yalnız o güne kadarki kayıtlar uygulanıyor. 29 Aralık arşivinde tablo Duruş +2 ve Sorgu Haritası +1’e indi; toplam artışla (49→52) aynı.
**Kural:** İki günü karşılaştıran hesapta her güne o gün bilinen veri uygulanır. İndirmenin kaynağı kullanıcıya sorulmadan önce kayıt, deneme sohbetleri ve bilgisayardaki dosyalar okunur.
**Koruma:** `araclar/istatistik/test_arsiv.py` › `test_bugunku_kendi_indirmemiz_dunden_dusulmez` (düzeltme geri alınınca kırmızı), her PR’da. ortak: yok: yalnız bu depodaki araç.
**Türdeş:** `portfoy_taramasi` kendi indirmemizi tarihine bakmadan her günün artışından düşüyordu; aynı işte düzeltildi (`test_baska_gunun_kendi_kaydi_taramayi_gizlemez`). `tek_dosya_taramasi` kendi kayıtlarımızı kullanmıyor.
**Anahtar:** istatistik arşivi, yeni organik, kendi-indirmeler.json, önceki gün, tarih süzgeci
