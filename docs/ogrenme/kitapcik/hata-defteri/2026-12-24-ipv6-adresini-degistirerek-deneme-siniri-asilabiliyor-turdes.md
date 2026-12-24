<!-- bolum: Güvenlik ve gizlilik -->
### IPv6 adresini değiştirerek deneme sınırı aşılabiliyor (türdeşler)
**Etiket:** proje=pusula-is-takip,destek-merkezi,termin-olasiligi,ivme-oneri-kaizen · tarih=2026-12-24 · ciddiyet=orta · bulan=claude · uygulanir=hepsi
**Nerede:** destek-merkezi (giriş kilidi, giriş ağ sınırı, demo açma), pusula-is-takip (girişsiz demo), termin-olasiligi (MCP ve sayfa isteği), ivme-oneri-kaizen (giriş, demo açma) (24 Aralık 2026)
**Ne oldu:** Sayaç tam IP adresiyle tutuluyordu; aynı /64 bloğundan gelen her yeni IPv6 adresi sıfırdan sayılıyordu.
**Kök neden:** Sınır IPv4 düşünülerek yazılmıştı: "bir adres = bir bağlantı" IPv6'da doğru değil.
**Nasıl yakalandı:** Diyalog denetimi (DIY-02); ana oturum türdeş taramasını istedi.
**Düzeltme:** `sinirAnahtari` IPv6'yı /64 bloğuna indirger, yalnız sayaç anahtarında kullanılır. ::ffff:10.0.0.5 biçimi IPv4 sayılır; sayılmasaydı vekilsiz yerel ağda bütün IPv4 kullanıcıları tek sayaca düşerdi. Pusula ayrıca CF-Connecting-IP başlığına koşulsuz güveniyordu, ortak gerçek-ip kuralına geçti.
**Kural:** IP ile sayan her sınır anahtarını ortak fonksiyondan alır; test aynı /64 ve komşu /64 ile dener.
**Koruma:** destek tests/gercek-ip.test.mjs ve tests/kararlar-19-aralik.test.mjs; pusula tests/server/gercek-ip.test.js ve tests/server/demo.test.js; termin tests/sinir-anahtari.test.ts; ivme tests/giris-siniri.integration.cjs
**Türdeş:** Diyalog'daki asıl fonksiyon ::ffff: önekini kendisi atmıyor; orada girdi önceden temizlendiği için sorun çıkmaz, ama kopyalayan proje dikkat etmeli.
**Anahtar:** IPv6, /64, hız sınırı, giriş kilidi, X-Forwarded-For
