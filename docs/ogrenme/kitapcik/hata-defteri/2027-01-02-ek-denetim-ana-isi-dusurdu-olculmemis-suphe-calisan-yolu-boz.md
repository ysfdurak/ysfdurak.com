<!-- bolum: Claude'un çalışma ortamı -->
### Ek denetim adımı ana işi düşürdü, ölçülmemiş şüphe çalışan yolu bozdu
**Etiket:** proje=otopano,claude-ortami · tarih=2027-01-02 · ciddiyet=orta · bulan=ci-test · uygulanir=claude-ortami
**Nerede:** otopano `excel/src/Otokat.vba` › TamFix; `excel/test/ar/runduz.py`, `excel/test/ar/runarsiv.py`
**Ne oldu:** Kod denetimi eklenince CI'da 45 denetim kırmızı oldu, rapor dosyalarının özeti kurulamadı. Aynı turda, gerçek Excel'de ölçülmemiş bir şüpheyle yazılan dosya okuyucu iki yaygın dosya türünü bozdu. İkisi de yayımlanmadı; okuyucu geri alındı.
**Kök neden:** Yeni adımın çağırdığı Evaluate LibreOffice'te hata verir ve çağrı korumasızdı. Koşulan test bu çağrıyı taklit ettiği için hatayı görmedi, öteki eklenti testleri koşulmadan iş bitti sayıldı. Okuyucuda ise çalışan yol, hata ölçülmeden değiştirildi ve eski yolla karşılaştırılmadı.
**Nasıl yakalandı:** İlki CI'da, ikincisi bağımsız denetimde.
**Düzeltme:** otopano#45: denetim adımının her hatası yakalanır; değişen formüller geri yazılır, özet kurulur, not düşer. Dosya okuma 1.3.6'daki gibi kaldı.
**Kural:** Çalışan yol, hata gerçek Excel'de ölçülmeden değiştirilmez; yeni yol eskisiyle aynı dosyalarda karşılaştırılır. Sonradan eklenen denetim ana işi düşüremez: her aşamasında hata verdirilir, sonucun aynı kaldığı sınanır. Testte taklit edilen çağrının taklitsiz koşan en az bir testi olur. Ortak kod değişince CI'daki adımların hepsi yerelde koşulur.
**Koruma:** `otopano/excel/test/ar/uslu_kod.py` (beş hata bilerek verdirilir, kitap hücre hücre karşılaştırılır), `otopano/excel/test/ar/runduz.py`. Ölçmeden değiştirme otomatik yakalanamaz: ölçüm gerçek Excel ister
**Türdeş:** yok: yalnız Claude'un çalışma düzeniyle ilgili; LibreOffice'in Excel'den ayrıldığı yerler aynı günkü iki Otopano kaydında arandı
**Anahtar:** LibreOffice, gerçek Excel, ölçüm, Evaluate, taklit, On Error, geri alma, okuyucu
