<!-- bolum: Claude'un çalışma ortamı -->
### Çakışmalı PR'da yalnız CodeQL yeşilken "hepsi yeşil" diye raporlandı
**Etiket:** proje=claude-ortami · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** PR raporu yazan alt ajan; GitHub denetim listesi
**Ne oldu:** Ana dalla çakışan bir PR için "hepsi yeşil" diye rapor edildi. Yeşil olan yalnız CodeQL'di; öteki iş akışları o commit'te koşmamıştı.
**Kök neden:** GitHub çakışan PR'da birleşme commit'i kuramadığı için `pull_request` iş akışlarını başlatmaz. CodeQL dalın kendisinde koşar ve yeşil kalır. Kırmızı olmaması yeşil sanıldı.
**Nasıl yakalandı:** Rapor PR'ın çakışma durumuyla karşılaştırılınca; `pr.sh birlestir` bu hâlde zaten durur.
**Düzeltme:** betikte değişiklik gerekmedi, `pr.sh birlestir` eksik iş akışında duruyordu; raporlama kuralı bu kayıtla yazıldı.
**Kural:** "Yeşil" demeden önce beklenen iş akışlarının adı sayılır ve PR'ın çakışmadığına bakılır. Başlamamış denetim yeşil değildir; PR'ın hazır olduğu `pr.sh birlestir` ile söylenir, listeye bakarak değil.
**Koruma:** `araclar/claude/pr.sh` › birlestir beklenen iş akışı eksikse durur; `araclar/claude/test_pr.sh` bunu dener (CI)
**Türdeş:** yok: yalnız Claude'un çalışma düzeniyle ilgili, proje kodu yok
**Anahtar:** çakışma, merge conflict, CodeQL, hepsi yeşil, başlamayan iş akışı, pull_request
