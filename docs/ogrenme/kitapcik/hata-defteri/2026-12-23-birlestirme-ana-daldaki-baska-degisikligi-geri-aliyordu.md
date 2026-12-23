<!-- bolum: Claude'un çalışma ortamı -->
### Birleştirme ana daldaki başka değişikliği geri alıyordu
**Etiket:** proje=ingilizce-ogrenme-atolyesi · tarih=2026-12-23 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** #56 dalının ana dalla birleştirilmesi (23 Aralık 2026)
**Ne oldu:** Dal `git merge -s ours origin/main` ile birleştirildi. Ana dala o sırada başka bir işten giren ekran testi değişikliği (#62) dalda silinmiş gibi oldu; PR birleşseydi 147 satır geri gidecekti.
**Kök neden:** İki ağacın aynı olduğu varsayıldı, fark çıktısı okunmadan sonraki komut aynı satırda çalıştı.
**Nasıl yakalandı:** Birleştirmeden önce alınan `git diff --stat` çıktısı beklenmeyen bir dosya gösteriyordu.
**Düzeltme:** Değişiklik geri alındı; birleşmeden önce `git diff --stat origin/main HEAD` yalnız PR'ın dosyalarını gösterdi.
**Kural:** `-s ours` kullanılmaz. PR birleşmeden önce ana dalla farkta yalnız PR'ın kendi dosyaları görünür.
**Koruma:** Otomatik değil: git'te bu ayrımı bilen bir denetim yok. Ana dalla farkın okunması birleştirme adımının parçası.
**Türdeş:** yok: yöntem yalnız bu birleştirmede kullanıldı; o gün birleşen öbür PR'lar düz birleştirmeyle girdi.
**Anahtar:** git, birleştirme, ours, geri alma, paralel oturum
