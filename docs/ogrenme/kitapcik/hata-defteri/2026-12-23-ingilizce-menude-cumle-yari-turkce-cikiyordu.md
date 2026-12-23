<!-- bolum: Arayüz -->
### İngilizce menüde cümle yarı Türkçe çıkıyordu
**Etiket:** proje=ShiftFlow · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** ShiftFlow tarayıcı sürümü, adım menüsü (`web/app.js`)
**Ne oldu:** İngilizce menüde "Seçilen columnsların hepsi…" gibi karışık açıklamalar vardı.
**Kök neden:** Açıklamanın önce ilk cümlesi kesiliyor, sonra çevriliyordu. Sözlükte metnin bütünü kayıtlı olduğu için kesik cümle bulunmadı ve sözcük kalıpları tek tek uygulandı. "örn." noktası da cümle sonu sayılıyordu.
**Nasıl yakalandı:** Yeni `turkce` ekran taramasıyla.
**Düzeltme:** Metin önce bütün çevrilir, sonra ilk cümlesi alınır; "örn." ve "e.g." bölmez (ShiftFlow#61).
**Kural:** Çeviri metnin bütününe uygulanır; kesme, kısaltma ve birleştirme çeviriden sonra yapılır.
**Koruma:** `ShiftFlow/tests/ekran/ekran_testleri.py` › `turkce` (web.yml'de koşar).
**Türdeş:** İngilizcesi olan öteki depolar aynı taramadan geçti; aynı desen çıkmadı.
**Anahtar:** çeviri, sözlük, ilk cümle, split, yarı çevrilmiş
