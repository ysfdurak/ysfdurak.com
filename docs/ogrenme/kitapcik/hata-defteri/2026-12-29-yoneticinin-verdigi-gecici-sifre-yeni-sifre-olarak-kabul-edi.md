<!-- bolum: Güvenlik ve gizlilik -->
### Yöneticinin verdiği geçici şifre yeni şifre olarak kabul edildi
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-29 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ivme-oneri-kaizen · `app/api/auth/route.ts` password (29 Aralık 2026)
**Ne oldu:** İlk girişte kişi, yöneticinin verdiği şifreyi "yeni şifre" diye aynen yazabiliyordu. Yönetici o şifreyi bildiği için hesap ona açık kalıyordu. Ekranda "başlangıç şifresinden farklı olmalı" yazıyordu.
**Kök neden:** Kural yalnız eski ortak demo şifresini engelliyordu; geçici şifre kişiye özel üretilmeye başlayınca kural güncellenmedi.
**Nasıl yakalandı:** Şirket kurulumu denemesinde ilk giriş adımında aynı şifre bilerek yazıldı.
**Düzeltme:** Şimdiki şifreyle aynı yeni şifre reddedilir.
**Kural:** Şifre değiştirme, yeni şifreyi eskisiyle karşılaştırır. Ekrandaki her "olmalı" cümlesinin sunucuda karşılığı ve testi olur.
**Koruma:** ivme-oneri-kaizen `tests/kor-test-acil.integration.cjs` (üçüncü bölüm). ortak: yok: kendi şifresini tutan üç proje var, ikisi denetliyor.
**Türdeş:** destek-merkezi ve emanet aynı şifreyi reddediyor (29 Aralık 2026, kod okuması). Diğerlerinde kişi şifre değiştirmiyor.
**Anahtar:** şifre, geçici şifre, must_change, ilk giriş
