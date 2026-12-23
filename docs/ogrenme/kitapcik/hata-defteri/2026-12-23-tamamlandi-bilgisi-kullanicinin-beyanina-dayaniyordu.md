<!-- bolum: Ürün ve iş mantığı -->
### Tamamlandı bilgisi kullanıcının beyanına dayanıyordu
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** İngilizce Atölyesi konuşma görevleri (`app.js` `nxv`)
**Ne oldu:** "Bu görevi yaptım" düğmesi hiç konuşmadan görevi, üniteyi ve XP'yi tamamlıyordu.
**Kök neden:** Mikrofon her cihazda olmadığı için tamamlama düğmeye bırakılmış, yazılı ikinci yol düşünülmemişti.
**Nasıl yakalandı:** Öğretmen gözüyle incelemede "bunu yapmadan geçebilir miyim" sorusuyla.
**Düzeltme:** Görev söylenen ya da yazılan cevapla biter; model cevabın kopyası, tekrarlanan kelime ve İngilizce olmayan metin geçmez.
**Kural:** Tamamlandı bilgisi işin kendi çıktısından gelir. Cihaz eksikse beyan değil, ikinci bir kanıt yolu konur.
**Koruma:** `tests/uretim_test.py` her PR'da boş, kopya ve tekrar cevabı dener.
**Türdeş:** Diğer öğrenme uygulamalarında (Diyalog Atölyesi, Aday Atölyesi, Kesit) aranmadı, bakılacak.
**Anahtar:** tamamlandı, kanıt, beyan, konuşma
