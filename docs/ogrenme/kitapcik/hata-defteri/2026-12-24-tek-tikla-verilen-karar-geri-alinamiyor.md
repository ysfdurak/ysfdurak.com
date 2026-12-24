<!-- bolum: Ürün ve iş mantığı -->
### Tek tıkla verilen karar geri alınamıyor
**Etiket:** proje=destek-merkezi · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** destek-merkezi `lib/domain.mjs` (`decision`), `app/ui.tsx` (24 Aralık 2026)
**Ne oldu:** Yanlış basılan onay ya da reddi düzeltmek için veren bölümün geri çekmesi, yeniden göndermesi ve yeniden onay gerekiyordu.
**Kök neden:** Karar tek yönlü tasarlanmıştı; hatalı tık senaryosu akışa hiç konmamıştı.
**Nasıl yakalandı:** Portföy denetiminde hoyrat kullanımda, onaydan hemen sonra reddetmek istenince.
**Düzeltme:** Kararı veren kişi ilk 10 dakikada geri alır. Reddin geri alınması kaydı yeniden etkinleştirdiği için kayıt girişindeki denetimler (çift giriş, 24 saat, talep sayısı) yeniden çalışır. Otomatik onay süresi dolmuşsa geri alma kapalıdır, yoksa sistem kaydı hemen onaylardı.
**Kural:** Tek tıkla verilen ve başkasını etkileyen her karar kısa süre geri alınabilir. Geri alma bir kaydı yeniden etkinleştiriyorsa giriş denetimleri atlanmaz ve arka plan kurallarının ne yapacağı düşünülür.
**Koruma:** tests/karar-geri-al.test.mjs, tests/yuk/test_senaryo.py (test_karar_geri_alinir)
**Türdeş:** İvme'de aşama geri alma (rollback) ve devir geri alma zaten var, bu iki yere yalnız arayüz metninden bakıldı. Kalkan'a bakılmadı.
**Anahtar:** geri al, onay, ret, yanlış tık, karar, süre penceresi
