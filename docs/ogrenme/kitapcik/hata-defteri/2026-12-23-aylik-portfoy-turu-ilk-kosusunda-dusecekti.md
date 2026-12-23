<!-- bolum: Sunucu, yük ve yayın -->
### Aylık portföy turu ilk koşusunda düşecekti
**Etiket:** proje=ysfdurak.com · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** `araclar/portfoy/tur.py`, `portfoy-turu.yml` (23 Aralık 2026)
**Ne oldu:** Her ayın 1'inde karar listesini çıkaran betik hiç çalışmıyordu. İlk zamanlı koşusu 1 Ocak'ta düşecek, o ayın karar soruları gelmeyecekti.
**Kök neden:** Tek tırnaklı metnin içinde kesme işareti vardı (1'inde); Python metni orada bitmiş saydı. Betik yalnız ayda bir koşan iş akışından çağrılıyor, hiçbir test onu içe aktarmıyordu.
**Nasıl yakalandı:** CodeQL kırmızısının günlüğü okunurken "Could not process some files due to syntax errors" satırı görüldü; bu uyarı taramayı kırmızı yapmıyor.
**Düzeltme:** Metin çift tırnağa alındı; betik gerçek açık issue listesiyle koşuldu.
**Kural:** Seyrek koşan betik, ilk koşusunu beklemeden PR testinde bir kez çalıştırılır. Türkçe metinde kesme işareti geçiyorsa dize çift tırnakla yazılır.
**Koruma:** `araclar/portfoy/test_kapsam.py` › `test_her_python_dosyasi_derlenir` (depodaki bütün .py dosyaları) ve `test_aylik_tur_raporu_uretilir`, her PR'da.
**Türdeş:** Depodaki öbür Python dosyalarının hepsi denendi, bozuk başka dosya yok.
**Anahtar:** SyntaxError, kesme işareti, zamanlanmış iş, portföy turu
