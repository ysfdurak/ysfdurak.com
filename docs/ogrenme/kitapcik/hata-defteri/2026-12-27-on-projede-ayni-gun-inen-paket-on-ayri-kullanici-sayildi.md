<!-- bolum: Belge ve içerik doğruluğu -->
### On projede aynı gün inen paket on ayrı kullanıcı sayıldı
**Etiket:** proje=ysfdurak.com · tarih=2026-12-27 · ciddiyet=orta · bulan=kullanici · uygulanir=vps
**Nerede:** `araclar/istatistik/arsiv.py` (Release organik hesabı) ve `kendi-indirmeler.json`
**Ne oldu:** Rapor bütün projelerde 95 organik Release indirmesi gösteriyordu. 38’i bizim denememiz ya da sürüm doğrulamamızdı (Kasım–Aralık), 10’u 22 Aralık’ta on depoda aynı anda birer kez inen `web.zip`’ti. Kalan 47.
**Kök neden:** (1) İndirme kaydı 14 Aralık’ta başladı; önceki denemeler ve 17 Aralık paket doğrulamaları geriye dönük yazılmadı. (2) Toplu kuralı her depoya tek tek bakıyordu; depolar arası iz paketlerde aranıyor, Release’te aranmıyordu. 23 Aralık kaydı on `web.zip`’i görmüş ama kaynağı bulunamadığı için organik bırakmıştı.
**Nasıl yakalandı:** Kullanıcı Sorgu Haritası için “bilgisayar denemesi için sen indirmiş olabilirsin” dedi, sonra aynı gözle bütün projelere bakılmasını istedi. Organik sayılan her dosya sohbet kayıtlarıyla tek tek eşleştirildi.
**Düzeltme:** Sohbette kanıtı bulunan indirmeler kayda eklendi. `portfoy_taramasi`: iki kayıt arasında aynı tür paket en az beş depoda fazladan indiyse ortak adet toplu sayılır.
**Kural:** Bir sayacı yorumlamadan önce hem aynı projenin içindeki hem projeler arasındaki örüntüye bakılır. Kayıt tutma kuralı sonradan konduysa kuraldan önceki dönem de taranır.
**Koruma:** `araclar/istatistik/test_arsiv.py` › `PortfoyTaramasi` (altı test; CI’da `python3 -m unittest`). ortak: yok: kural yalnız bu aracın hesabında.
**Türdeş:** Paket (ghcr) tarafında aynı kural zaten var (`toplu_paket_gunleri`). Açık kalan: arşivden önce altı depoda (Arıza Defteri, Diyalog, Emanet, İvme 1.2.0, Pusula, Zimmet 0.3.0) kaynak ve kurulum kiti birlikte birer kez fazladan inmiş; aynı işin izine benziyor ama kanıtı yok, organik bırakıldı.
**Anahtar:** organik indirme, istatistik arşivi, web.zip, toplu, tarama, portföy, kendi-indirmeler
