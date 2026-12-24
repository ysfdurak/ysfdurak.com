<!-- bolum: Claude'un çalışma ortamı -->
### Yük kapısı yeşil koşuyu göremiyordu, koşu listesi argüman sınırını aşıyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** `araclar/claude/pr.sh` → `yuk_kapisi()`.
**Ne oldu:** diyalog-atolyesi#87 birleştirilirken kapı "bu dalla koşmuş yük testi yok" dedi; oysa 17:21'de başlayan yeşil koşu vardı.
**Kök neden:** 50 koşunun tam JSON'u (~640 KB) python'a komut satırı argümanı olarak veriliyordu; Linux'ta tek argüman 128 KB'ı aşamaz, python hiç çalışmadı ("Argument list too long"), boş sonuç "koşu yok" sayıldı. Testteki örnek liste küçük olduğu için yakalanmadı.
**Nasıl yakalandı:** Kapının ilk gerçek kullanımında, eşleşmesi gereken koşu elle kontrol edilince.
**Düzeltme:** Listeden yalnız beş alan alınıyor (birkaç KB); python çalışmazsa kapı "denetlenemedi" diyerek durur, "koşu yok" demez.
**Kural:** Dış komut çıktısını argümanla geçirirken boyutu sınırla; denetim kendi hatasında "bulgu yok" değil "denetlenemedi" demeli. Test verisi gerçek boyutta da olmalı.
**Koruma:** `araclar/claude/test_pr.sh` "yük kapısı: büyük koşu listesinde yeşil koşu bulunur" (700 KB'lık liste; eski kodda kırmızı).
**Türdeş:** pr.sh'nin öteki gh çağrıları (`check-runs`, `actions/runs`) çıktıyı `--jq` ile süzüp küçük değer döndürüyor; argümana büyük JSON veren başka yer yok.
**Anahtar:** argüman sınırı, E2BIG, yük kapısı, sessiz geçme
