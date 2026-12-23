<!-- bolum: Sunucu, yük ve yayın -->
### Kaynak dalındaki aylık iş hiç başlamadı, izleme de bunu okunamadı sandı
**Etiket:** proje=kesit-sql · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** `scripts/is-izleme.mjs`, `sunucu/tetik/tetik.py`, `sunucu/tetik/takvim.txt`; Kesit SQL, Python ve Power BI'ın `durum.yml` dosyaları (23 Aralık 2026)
**Ne oldu:** Üç Kesit deposunda belgenin son doğrulaması 180 günü geçti mi diye her ay bakması gereken iş zamanında hiç başlamadı; yalnız kod gönderilince koştu. Günlük izleme de altı açık depoyu "bakılamadı" diye yazdı ve çözüm olarak gizli anahtar önerdi.
**Kök neden:** GitHub zamanlamayı yalnız ana dalda çalıştırır, dosyalar ise `kaynak` dalındaydı. Sunucudaki tetikçi de her işi ana dalda başlatıyordu. İzleme "dosya yok" (404) ile "yetki yok" (403) cevabını aynı saydığı için eksik, yetki sorunu gibi göründü.
**Nasıl yakalandı:** "Okunamadı" denen depoların herkese açık olduğu fark edilince her dosyanın cevap kodu tek tek okundu.
**Düzeltme:** Takvimde `depo@dal` yazılabiliyor, üç Kesit satırı eklendi. İzleme 404'te `kaynak` dalına bakıyor, yalnız 403'ü "bakılamadı" sayıyor.
**Kural:** Ana dal dışında duran dosyanın `schedule` satırına güvenilmez, takvime dalıyla yazılır. Denetim "yok" ile "okuyamadım"ı ayrı raporlar.
**Koruma:** `scripts/is-izleme.test.mjs` › "ana dalda olmayan dosya", `sunucu/tetik/test_tetik.py` › `test_dal_yazilan_satir_o_dalda_baslar`, her PR'da; `is-izleme.yml` takvimde olmayan kaynak dalı işini her gün arar.
**Türdeş:** Erişilebilen 34 deponun iş akışlarına canlı bakıldı; `kaynak` dalında zamanlanmış başka iş yok (istatistik ve sorter-studio okunamadı).
**Anahtar:** schedule, varsayılan dal, kaynak dalı, workflow_dispatch, 404, 403, IZLEME_TOKEN, tetikçi
