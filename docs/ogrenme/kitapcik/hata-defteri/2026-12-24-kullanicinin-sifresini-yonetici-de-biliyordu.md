<!-- bolum: Güvenlik ve gizlilik -->
### Kullanıcının şifresini yönetici de biliyordu
**Etiket:** proje=emanet · tarih=2026-12-24 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** Emanet › Kullanıcılar (24 Aralık 2026)
**Ne oldu:** Kullanıcı kendi şifresini değiştiremiyor, hesaplar tek tek açılıyordu. Yüzlerce kişilik kurumda günler alır; "bunu kim yaptı" kaydı da tartışmalı olur.
**Kök neden:** Hesap ekranı demo için yazılmıştı.
**Nasıl yakalandı:** Kurum kurulumu adım adım izlenince.
**Düzeltme:** Yöneticinin verdiği şifre geçici: değişmeden hiçbir uç çalışmaz. "Şifrem" ekranı. Çağrı açan hesapları listeden açılır.
**Kural:** Yöneticinin verdiği şifre ilk girişte değişir ve bu sunucuda zorlanır.
**Koruma:** `emanet` tests/test_sifre.py.
**Türdeş:** Destek, Kalkan ve Zimmet'te kendi parolasını değiştirme F paketinde ayrıca bakılacak.
**Anahtar:** geçici şifre, ilk giriş, toplu hesap
