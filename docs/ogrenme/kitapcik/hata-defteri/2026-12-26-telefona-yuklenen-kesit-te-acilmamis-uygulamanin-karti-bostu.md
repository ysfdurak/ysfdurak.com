<!-- bolum: Arayüz -->
### Telefona yüklenen Kesit'te açılmamış uygulamanın kartı boştu
**Etiket:** proje=ysfdurak.github.io · tarih=2026-12-26 · ciddiyet=orta · bulan=kullanici · uygulanir=statik
**Nerede:** kesit.ysfdurak.com ana sayfası, telefona yüklenmiş ya da dönen kullanıcıya açılan kısa düzen
**Ne oldu:** SQL, Power BI ve Python kartında son ders yazıyordu; hiç açılmamış Excel ve İstatistik kartında yalnız ad ve düğme vardı.
**Kök neden:** Kısa düzen beş kartın tanıtım metnini birden gizliyordu. Yerine geçecek "Son ders" satırı ise yalnız açılmış uygulamada doluyor.
**Nasıl yakalandı:** Kullanıcı kendi telefonunda gördü. Uçtan uca test beş uygulamayı da açtıktan sonra bakıyordu, bu yüzden boş kart hiç oluşmuyordu.
**Düzeltme:** Hiç başlanmamış uygulamanın kartında tanıtım metni kalır (`html.donen .app.baslandi p`). Simgenin kısayollarına İstatistik, Kesit Python'daki kardeş uygulamalar kutusuna İstatistik ve Excel eklendi.
**Kural:** Kişisel veriyle dolan ekran üç durumda denenir: hiç kullanılmamış, bir kısmı kullanılmış, hepsi kullanılmış. Bir metni gizleyen düzen yerine ne geldiğini de denetler.
**Koruma:** ysfdurak.github.io `tests/gezinme/gezinme.py`: yalnız SQL açılmışken öteki dört kartın metni görünür olmalı.
**Türdeş:** Beş Kesit'te üç uygulamalı dönemden kalan listeler tarandı; yalnız Kesit Python'un Hakkında sayfası eksikti (kesit-python #88, #89).
**Anahtar:** Kesit, PWA, telefona yükle, boş kart, dönen kullanıcı, kısa düzen
