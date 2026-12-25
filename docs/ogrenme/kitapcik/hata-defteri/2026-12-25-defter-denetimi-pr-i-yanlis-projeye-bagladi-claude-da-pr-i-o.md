<!-- bolum: Claude'un çalışma ortamı -->
### Defter denetimi PR'ı yanlış projeye bağladı, Claude da PR'ı okumadan anlattı
**Etiket:** proje=ysfdurak.com · tarih=2026-12-25 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** `tools/hata_defteri_canli.py` › `duzeltme_atiflari`; site #694
**Ne oldu:** Denetim "düzeltme ana dalda değil (kiyas#52, emanet#104)" deyip site PR'larını kırmızı yaptı. O düzeltmeler çoktan ana daldaydı. Claude da iki PR'ı açmadan, denetim iletisindeki kayıt başlığına bakıp kullanıcıya "hata düzeltmesi" diye anlattı ve birleştirme onayı istedi; ikisi de yalnız test ekliyordu.
**Kök neden:** "shiftflow #52" ve "Pusula #104" gibi kısa ya da küçük harfli adlar depo sayılmıyor, numara kaydın projesine yazılıyordu. O numarada PR yokken sessizdi; Kıyas'ta 52, Emanet'te 104 açılınca kırmızı oldu.
**Nasıl yakalandı:** Birleştirmeden önce PR'ların içeriği okununca anlatılanla tutmadı.
**Düzeltme:** Kısa adlar depoya eşlenir, "PR" sözcüğü olmadan da numara satırdaki projeye yazılır (ysfdurak.com #694).
**Kural:** Onay istenen PR, başlığı ve değişen dosyaları okunduktan sonra anlatılır; denetim iletisi PR'ın ne yaptığını söylemez.
**Koruma:** `tools/test_hata_defteri_canli.py`; PR'ı okuyarak anlatma kuralı otomatikleşmiyor, bu kayıtla hatırlatılır.
**Türdeş:** Aynı eşleme yalnız bu betikte yapılıyor.
**Anahtar:** defter-depolar, yanlış kırmızı, PR numarası, kısa ad, onay isteme
