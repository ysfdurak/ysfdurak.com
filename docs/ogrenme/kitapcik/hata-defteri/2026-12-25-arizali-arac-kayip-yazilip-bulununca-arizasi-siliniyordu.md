<!-- bolum: Ürün ve iş mantığı -->
### Arızalı araç kayıp yazılıp bulununca arızası siliniyordu
**Etiket:** proje=zimmet · tarih=2026-12-25 · ciddiyet=yuksek · bulan=claude · uygulanir=vps
**Nerede:** Zimmet, `kayipKarar` ve `durumDegistir`
**Ne oldu:** Vardiya başı kontrolde "fren çalışmıyor" denen araç iade edilmeden kayıp yazılıp sonra "bulundu" denince doğrudan "uygun" oluyordu; arıza kaydı boşa düşüyor, araç kioskta alınabiliyordu.
**Kök neden:** Ekipmanın tek durum alanı var; "kayıp" yazılınca önceki "kullanım dışı" bilgisi eziliyordu.
**Nasıl yakalandı:** İSG onayı eklenirken onayı atlatabilecek yollar tek tek aranınca.
**Düzeltme:** Araç bulununca son geri açılıştan sonra kullanım dışına düşmüş mü diye geçmişe bakılır; düşmüşse kullanım dışına döner ve onay bekler (zimmet 0.8.0).
**Kural:** Bir onay kapısı eklenince onu dolanan bütün durum geçişleri aranır; yeni durum, kapanmamış eski durumu silmez.
**Koruma:** `zimmet` tests/isg-onayi.test.js ("arıza unutulmaz"), her PR'da.
**Türdeş:** Kayıp ekipman durumu yalnız Zimmet'te var; Arıza Defteri, Nabız ve Kalkan'da bu geçiş yok.
**Anahtar:** durum geçişi, kayıp, bulundu, arıza, onay atlatma
