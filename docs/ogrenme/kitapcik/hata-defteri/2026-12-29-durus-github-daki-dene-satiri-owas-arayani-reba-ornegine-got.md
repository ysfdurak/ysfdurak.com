<!-- bolum: Ürün ve iş mantığı -->
### GitHub'daki "Dene" satırı OWAS arayanı REBA örneğine götürüyordu (Duruş) (tekrar)
**Etiket:** proje=durus-ergonomi · tarih=2026-12-29 · ciddiyet=orta · bulan=kullanici · uygulanir=statik
**Nerede:** durus-ergonomi, README "1. Dene" satırı ve ana ekrandaki "1 dakikada örnekle dene"
**Ne oldu:** README'deki adresi açıp örnek düğmesine basan kişi doğrudan 3. adımda REBA sonucunu görüyordu. OWAS'ı denemesi istenen kişi için yanlış yöntem.
**Kök neden:** Aynı gün "Örnek kareyle dene" düzeltilirken bu düğme de görüldü, "REBA olduğunu söylüyor" denip bırakıldı. Kişinin nereden geldiği (GitHub sayfası, yazışma) hesaba katılmadı.
**Nasıl yakalandı:** Kullanıcı GitHub'daki bağlantıya telefonunda tıklayınca.
**Düzeltme:** durus-ergonomi #118 (2.0.30): `#ornek-owas`, `#ornek-rula`, `#ornek-reba` adresleri örneği o yöntemle açar; README'de üç bağlantı var.
**Kural:** Birine "şunu dene" denecek yol, gönderilecek bağlantıdan başlayarak onun tıklayacağı sırayla denenir. Genel örnek düğmesi belirli bir yöntemi arayana gösterilmez.
**Koruma:** `test_ornek_adresten` üç adresi TR ve EN açar, iş türünü, yöntemi ve iletiyi denetler. ortak: yok: örnek akışı her projede farklı.
**Türdeş:** İngilizce README'deki "Try it" satırı aynıydı, birlikte düzeltildi.
**Anahtar:** örnek veri, README, doğrudan bağlantı, OWAS, ilk açılış
