<!-- bolum: Ürün ve iş mantığı -->
### Hazır import'u değiştiren doğru çözüm NameError alıyordu
**Etiket:** proje=kesit-python · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** kesit-python · `kaynak/pyworker.js` › `_pp_run`, `tools/verify.py` (24 Aralık 2026)
**Ne oldu:** `Path` yerine `os.path` kullanan doğru kod "Test başarısız (NameError)" aldı; öğrenci hatayı kendi kodunda aradı.
**Kök neden:** Testler öğrencinin ad alanında çalışıyor ve hazır koddaki import'un orada kalacağını varsayıyordu. Denetim yalnız örnek çözümü denediği için görünmedi.
**Nasıl yakalandı:** Aynı çözümü import adını değiştirerek göndermek.
**Düzeltme:** Test başlamadan, testin andığı ama eksik olan hazır import tamamlanır. Öğrencinin kendi kodunda import'suz kullandığı ad tamamlanmaz.
**Kural:** Test, öğrencinin değiştirebileceği satıra dayanmaz; dayanıyorsa motor o adı sağlar. Denetim örnek çözümün yanında başka yoldan çözümü de dener.
**Koruma:** `tests/hazir_import.py` (kesit-python kaynak, progress-quality.yml)
**Türdeş:** Bağlı 409 görev tek kuralla kapsandı; 376'sı adı değiştirilmiş çözümle denendi (24'ü yerelde olmayan paket yüzünden sınanamadı). Arena, pratik ve sınav aynı yoldan geçiyor.
**Anahtar:** NameError, import, hazır kod, haksız ret, Pyodide
