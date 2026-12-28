<!-- bolum: Claude'un çalışma ortamı -->
### Sabah kontrolü yalnız iki teste bakıyordu, öteki projelerin tek gecelik kırmızısı görülmüyordu
**Etiket:** proje=ortak · tarih=2026-12-26 · ciddiyet=orta · bulan=claude · uygulanir=claude-ortami
**Nerede:** sabah görevi (Bölüm 1), `scripts/is-izleme.mjs`
**Ne oldu:** Aday Atölyesi'nin gece yük testi 25 Aralık'ta %17 hatayla kırmızı bitti; sabah özeti "bulgular şunlar" derken onu hiç anmadı, akşam fark edildi. 26 Aralık'ta bütün depolar taranınca hafta sonu hoyrat testlerinden 7'sinin de kırmızı olduğu görüldü.
**Kök neden:** Sabah görevi yalnız adı yazılı işlere (ortak yük, Pusula, istemci, görsel) bakıyordu. "Zamanlanmış iş izleme" ise üst üste üç kırmızı bekliyor; haftalık işte bu üç hafta demek.
**Nasıl yakalandı:** Açık PR'lar taranırken ana dalların son koşularına da bakılınca.
**Düzeltme:** `scripts/ana-dal-kirmizi.mjs` 37 depoda her iş akışının son koşusunu okur; sabah görevine eklendi. Yedek koşunun yeşili son 24 saatin kırmızısını örtmez.
**Kural:** İzleme listesi elle yazılmaz, envanterden türetilir. "Temiz" yalnız bakılan yer için söylenir; bakılamayan depo adıyla yazılır.
**Koruma:** `scripts/ana-dal-kirmizi.test.mjs` (site kontrolünün birim testlerinde): tek gecelik kırmızı görülür, atlayan yedek koşu örtmez, haftalık kırmızı listede kalır.
**Türdeş:** `is-izleme.mjs` eşiği bilerek üç: issue açıyor, tek gecelik gürültüde açmamalı.
**Anahtar:** sabah görevi, izleme, kırmızı, ana dal, tarama, hoyrat
