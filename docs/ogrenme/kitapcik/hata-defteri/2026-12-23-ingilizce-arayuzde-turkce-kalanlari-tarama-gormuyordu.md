<!-- bolum: Arayüz -->
### İngilizce arayüzde Türkçe kalanları tarama görmüyordu
**Etiket:** proje=ShiftFlow · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=masaustu
**Nerede:** ShiftFlow 3.15.0 Windows, İngilizce arayüz (23 Aralık 2026)
**Ne oldu:** "Tam İngilizce arayüz" diye yayımlanan sürümde 12 yerde Türkçe kaldı: "Al" ve "İptal" düğmeleri, "hepsi", "Quantity (Toplam)", "Yeni iş akışı" (dosya adında), "84.711 rows", Excel'de "01.11.2011".
**Kök neden:** Dil taraması dört harften kısa sözcükleri, sayı kutusunun özel metnini, dosya alma ve ilerleme penceresini okumuyordu. Motorun ürettiği adlar, sayılar ve tarihler de sözlükten geçmiyordu.
**Nasıl yakalandı:** 84.711 satırlık İngiltere satış verisiyle Windows'ta baştan sona deneme.
**Düzeltme:** Metinler çevrildi; sayı ve tarih arayüz diline göre yazılır (ShiftFlow #59).
**Kural:** Dil taraması her pencereyi ve her metin türünü açar; istisna listesine giren Türkçe metin gerekçesiz bırakılmaz.
**Koruma:** `ShiftFlow/tests/test_ui_dil_tarama.py` (dil taraması genişletildi) ve `ShiftFlow/tests/test_ui_dil.py` › `test_windows_trial_leftovers_are_english`; her PR'da.
**Türdeş:** Aynı gün Bütçe'nin İngilizce Power Query şablonunda da aynı tür kalıntı bulundu ve düzeltildi (ayrı kayıt).
**Anahtar:** İngilizce, Türkçe kalan, dil taraması, sayı biçimi, tarih biçimi, ShiftFlow
