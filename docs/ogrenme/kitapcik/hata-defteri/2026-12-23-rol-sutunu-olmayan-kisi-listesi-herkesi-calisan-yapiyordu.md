<!-- bolum: Ürün ve iş mantığı -->
### Rol sütunu olmayan kişi listesi herkesi Çalışan yapıyordu
**Etiket:** proje=ivme-oneri-kaizen · tarih=2026-12-23 · ciddiyet=kritik · bulan=claude · uygulanir=vps
**Nerede:** İvme `app/api/command/route.ts` › `importUsers`, `lib/rehber.ts`
**Ne oldu:** Rol sütunu olmayan Excel yüklenince ya da Microsoft 365'ten ikinci kez kişi getirilince yönetici dahil herkes uyarısız Çalışan oluyordu. Tek yönetici varsa uygulama içinden dönüş yoktu.
**Kök neden:** Boş hücre "değiştirme" değil "varsayılan değer" sayılıyordu. Önizleme kaç kişinin güncelleneceğini yazıyor, neyin değişeceğini yazmıyordu.
**Nasıl yakalandı:** Portföy denetiminde mevcut kullanıcı listesi rolsüz dışa yazılıp geri yüklendi.
**Düzeltme:** Boş rol mevcut rolü korur. Rolü değişecekler adıyla listelenir ve ayrıca onaylanır; yönetici kendi yetkisini dosyayla kaldıramaz (ivme PR #116).
**Kural:** Toplu güncellemede boş hücre mevcut değeri korur. Yetki değiştiren aktarım, kimin neden neye döndüğünü gösterip ayrıca onay ister.
**Koruma:** İvme `tests/kurum-ilk.integration.cjs`, her PR'da.
**Türdeş:** Kalkan, Zimmet, Emanet, Aday, Destek, Arıza Defteri, Nabız ve Pusula'da arandı; aynı kalıp yok. Arıza Defteri boş rolü zaten koruyor.
**Anahtar:** toplu kullanıcı, içe aktarma, rol, yetki kaybı, Microsoft 365
