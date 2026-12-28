<!-- bolum: Ürün ve iş mantığı -->
### Makineden uzun süren eş zamanlı iş çevrime hiç girmiyordu (Video İş Etüdü)
**Etiket:** proje=video-zaman-etudu · tarih=2026-12-28 · ciddiyet=yuksek · bulan=claude · uygulanir=statik,masaustu
**Nerede:** video-zaman-etudu, web ve Windows hesap çekirdeği
**Ne oldu:** Makine çalışırken yapılan iş makineden uzun sürse de çevrime katılmıyordu. Groover 13.12 ve 13.16 sorularında standart süre %4,7 ve %6,6 kısa çıktı.
**Kök neden:** Kural "makine içindeki iş çevrime eklenmez" diye tek duruma göre yazılmıştı; işin makineyi aştığı durum hiç düşünülmemişti.
**Nasıl yakalandı:** Yayımlanmış çözümlü sorularla karşılaştırırken (28 Aralık 2026).
**Düzeltme:** video-zaman-etudu #91: makine payı ile o sıradaki işin payından büyük olanı alınır. Eski etütler kendi kuralıyla açılır.
**Kural:** "Eklenmez" ya da "sayılmaz" diyen her hesap kuralı, sınırın aşıldığı durumla da sınanır.
**Koruma:** `video-zaman-etudu/Web/tests/v33.test.mjs` ve `video-zaman-etudu/Checks/ExtraChecks.cs` (CI); eski kuralla kırmızı.
**Türdeş:** Yalnız bu programda makine adımı var; öteki projelerde karşılığı yok.
**Anahtar:** eş zamanlı iş, makine adımı, çevrim, standart süre, Groover
