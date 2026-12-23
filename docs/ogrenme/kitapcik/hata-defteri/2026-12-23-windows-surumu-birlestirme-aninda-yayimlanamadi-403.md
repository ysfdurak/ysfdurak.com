<!-- bolum: Sunucu, yük ve yayın -->
### Windows sürümü birleştirme anında yayımlanamadı (403)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-22 · ciddiyet=orta · bulan=claude · uygulanir=masaustu
**Nerede:** Duruş `.github/workflows/masaustu.yml`, "Release oluştur" adımı (22 Aralık 2026, 2.0.14)
**Ne oldu:** PR birleşince web yeni sürüme geçti, Windows sürümü yayımlanmadı: GitHub "Resource not accessible by integration" (403) verdi. PR'daki denetimlerin hepsi yeşildi.
**Kök neden:** Kesinleşmedi. Olası neden: birleşen commit iş akışı dosyasını da değiştiriyordu; GitHub böyle bir commit'e etiket açmak için iş akışı belirtecinde olmayan ek izin isteyebilir. Aynı iş, sonraki commit'te izin değişmeden geçti.
**Nasıl yakalandı:** Birleştirmeden sonra son yayımlanan sürüm numarasına bakılınca.
**Düzeltme:** İş akışı ana daldan `surum=v2.0.14` ile elle çalıştırıldı, sürüm yayımlandı.
**Kural:** Masaüstü sürümü olan projede birleştirmeden sonra son Release numarası `desktop/package.json` ile karşılaştırılır. İş akışı dosyası değişikliği ile sürüm artışı ayrı PR'larda yapılır.
**Koruma:** Otomatik koruma yok: neden kesinleşmediği için denetim yazılmadı; şimdilik yalnız iş akışının kendisi kırmızı olur.
**Türdeş:** Video İş Etüdü ve ShiftFlow'un yayın iş akışlarında denenmedi.
**Anahtar:** Release, 403, workflow izni, masaüstü, sürüm yayımlama, Duruş
