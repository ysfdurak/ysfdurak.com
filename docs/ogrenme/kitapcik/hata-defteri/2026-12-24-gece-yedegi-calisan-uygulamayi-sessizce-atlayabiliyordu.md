<!-- bolum: Sunucu, yük ve yayın -->
### Gece yedeği çalışan uygulamayı sessizce atlayabiliyordu
**Etiket:** proje=ysfdurak.com · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** sunucu/yedek.sh, geri-yukleme-provasi.sh; şablon yuk/ortak/calistir.sh (24 Aralık 2026)
**Ne oldu:** Sunucu yoğunken gece yedeği bir uygulamayı hiç yazmadan geçebiliyordu: ne hata, ne "atlandı" satırı. Testte 5 koşunun 4'ünde görüldü; canlıda olup olmadığı bilinmiyor.
**Kök neden:** "docker ps | grep -q AD" pipefail altında. grep ilk eşleşmede çıkar, docker yazamayıp hata verir, çalışan kap "yok" sayılır.
**Nasıl yakalandı:** Yedek testi başka işler sürerken art arda koşunca kırmızı oldu; "ara sıra" diye geçilmeyip nedeni arandı.
**Düzeltme:** Kap listesi bir kez değişkene alınır, arama ondan yapılır.
**Kural:** Bazen kırmızı olan test yeniden denenip geçilmez, nedeni bulunur. pipefail altında uzun çıktı "grep -q"ya borulanmaz.
**Koruma:** araclar/guvenlik/tara.py → pipefail-grep (haftalık, bütün depolar); sunucu/test/yedek-sqlite.test.sh
**Türdeş:** Bütün depolarda arandı: Aday ve Destek duman testlerinde aynı desen vardı, düzeltildi.
**Anahtar:** pipefail, grep -q, SIGPIPE, sessiz atlama, yedek
