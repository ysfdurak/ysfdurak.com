<!-- bolum: Claude'un çalışma ortamı -->
### İş akışındaki çeviri denetimi yerelde koşulmadan dal teslim edildi, CI kırmızısı görülmedi
**Etiket:** proje=claude-ortami · tarih=2027-01-01 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** Emanet düzeltme dalları; `.github/workflows/test.yml` içindeki `i18n_kontrol.py` adımı
**Ne oldu:** İki Emanet dalının Testler iş akışı 2bbc3b8 ve karşılığı commit'ten beri kırmızıydı: yetki kaydındaki not çeviri işlevinin dışındaydı. Teslim raporu test takımının geçtiğini ve çeviri koşusunun yapılmadığını yazdı, CI'ın kırmızı olduğunu yazmadı.
**Kök neden:** Yerelde yalnız test takımı koşuldu; iş akışındaki saniyelik denetimler ayrı adım olduğu için atlandı. Gönderdikten sonra dalın CI sonucuna bakılmadı.
**Nasıl yakalandı:** Birleştirmeden önce dalın iş akışlarına bakılınca.
**Düzeltme:** not çeviri kataloğuna alındı (Emanet 8108c27, PR 123 ile ana dalda); Testler yeşile döndü.
**Kural:** Teslimden önce iş akışındaki ucuz denetimler (i18n_kontrol, ogrenme-kontrol) yerelde koşulur ve raporda adıyla yazılır. "Testler geçti" cümlesi, gönderilen son commit'in CI sonucu okunmadan kurulmaz; koşulmayan denetim eksik iş sayılır.
**Koruma:** Emanet'in Testler iş akışındaki çeviri denetimi kırmızı verir; `araclar/claude/pr.sh` › birlestir kırmızı ya da eksik iş akışında durur. Teslim raporunun kendisi otomatik denetlenmiyor
**Türdeş:** yok: yalnız Claude'un çalışma düzeniyle ilgili; aynı günkü "Çakışmalı PR'da yalnız CodeQL yeşilken" kaydıyla aynı aileden, orada iş akışı hiç başlamamıştı
**Anahtar:** i18n_kontrol, ogrenme-kontrol, CI kırmızı, testler geçti, teslim raporu, ucuz denetim
