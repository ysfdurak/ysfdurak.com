<!-- bolum: Claude'un çalışma ortamı -->
### Türdeş satırına "bakılmadı" yazmak yetiyordu, aynı hata öteki projede kaldı (tekrar)
**Etiket:** proje=ysfdurak.com · tarih=2026-12-30 · ciddiyet=yuksek · bulan=kullanici · uygulanir=claude-ortami
**Nerede:** `tools/hata-defteri-kontrol.py`
**Ne oldu:** 23 Aralık'tan beri açılan 558 kaydın 116'sında Türdeş satırı işi açık bırakmıştı. RULA tablosu 23 Aralık'ta uygulamada düzeltildi, sitedeki formlara geçilmedi; 29 Aralık'ta aynı hücre indirilen formda yanlış çıktı.
**Kök neden:** Denetim satırın var olup olmadığına bakıyordu, içinde ne yazdığını okumuyordu. RULA kaydından sonra yazılan "bakılmayan türdeşle kayıt kapanmaz" kuralı da denetime bağlanmadı.
**Nasıl yakalandı:** Kullanıcı "aksiyon almamıza rağmen neden yaşandı" diye sordu; tekrar kayıtları kök nedenine göre ayrılınca en büyük grup yayılmayan düzeltmeler çıktı.
**Düzeltme:** Yeni kayıtta işi açık bırakan söz geçerse denetim kırmızı olur; açık iş numarası da geçirmez (kullanıcının kararı). Kural ve Koruma satırı da boş olamaz. Satır ayrıca envanterle karşılaştırılır: türdeş depolardan adı geçmeyen ya da sonucu yazılmayan eksik sayılır (kullanıcının önerisi: sistemdeki ile fizikseli karşılaştır). Her deponun yanında bakılan commit yazar; aynı numara iki depoda geçemez (önerisi: sayımda aynı barkodu tekrar okutanı yakala).
**Kural:** Alanın dolu olması yapıldığı anlamına gelmez: denetim, işin yapılmadığını söyleyen sözü de okur ve yapılanı beklenen listeyle karşılaştırır.
**Koruma:** `tools/test_hata_defteri.py` → `AcikTurdes`, `TurdesSayimi`, `TurdesKaniti`; `python3 tools/hata-defteri-kontrol.py` her PR'da koşar.
**Türdeş:** Bu depodaki gerekçe ve istisna denetimleri `grep` ile arandı (ysfdurak.com@5ca0941). Aynı dosyada boş Kural ve Koruma satırı geçiyordu, kapatıldı. Güvenlik istisnalarında gerekçe zorlanmıyordu (30 istisnanın hepsi dolu), `araclar/guvenlik/test_tara.py` testi eklendi. `araclar/portfoy/kapsam.py` ve `sure.py` boş gerekçeyi zaten reddediyor.
**Anahtar:** türdeş, yokoten, tekrar, hata defteri denetimi, RULA
