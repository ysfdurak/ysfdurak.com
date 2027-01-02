<!-- bolum: Ürün ve iş mantığı -->
### Bir ölçü okunurken çökünce bütün ölçüm sonucu bozuluyordu
**Etiket:** proje=measure-sieve · tarih=2027-01-02 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** `mcp/desktop.ps1` (sorgu döngüsü)
**Ne oldu:** `degerleri_olc` açık Power BI'dan değer okurken tek bir bozuk ölçü varsa çıktının tamamı geçersiz JSON oluyor, hiçbir sonuç alınamıyordu.
**Kök neden:** Sorgu açılınca `"rows":[` çıktıya hemen yazılıyordu. Motor hatayı bazen sorgu açılırken değil ilk satır okunurken verir; hata kaydı yarım kalmış satırın üstüne ekleniyordu.
**Nasıl yakalandı:** Yeni adım sorguları CI'daki gerçek Power BI Desktop'ta sekiz ağır raporun bütün ölçülerinde çalıştırılırken. Birim testlerdeki sahte motor hiç satır okuma hatası vermiyordu.
**Düzeltme:** Her sorgunun sonucu ayrı bir tampona yazılır, yalnız tamamlanınca çıktıya eklenir.
**Kural:** Hata verebilecek bir iş sürerken ortak çıktıya parça parça yazılmaz; önce ayrı yerde tamamlanır. Dış motora giden özellik sahte motorla değil gerçeğiyle, bozuk ölçüsü olan gerçek dosyada da denenir.
**Koruma:** `desktop-dugmesi/test/zor-raporlar.ps1` (iş akışı "Power BI Desktop düğmesi"; sekiz raporda `adimlar.mjs` çalıştırır, "Life expectancy" raporunda bozuk ölçü var).
**Türdeş:** `desktop-dugmesi/measure-sieve.ps1` listeyi önce toplayıp sonra birleştiriyor, etkilenmiyor. Öteki projelerde PowerShell ile parça parça JSON yazan yer yok.
**Anahtar:** JSON, StringBuilder, ExecuteReader, Read, yarım çıktı, PowerShell, Measure Sieve
