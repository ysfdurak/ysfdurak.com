<!-- bolum: Ürün ve iş mantığı -->
### Eşleştir (DÜŞEYARA) I harfi geçen kodlarda büyük/küçük harf farkını eşleştirmedi
**Etiket:** proje=ShiftFlow · tarih=2026-12-27 · ciddiyet=yuksek · bulan=claude · uygulanir=hepsi
**Nerede:** ShiftFlow, `shiftflow/engine/values.py` (`tr_lower`), `operations.py` (`_run_lookup`), `expression.py`
**Ne oldu:** `IST-01` ile `ist-01`, `KIT-3` ile `kit-3` eşleşmedi; 500.000 satırlık veride 416.892 satır bulundu, `ist-01` yazan 83.108 satırın hepsi boş kaldı. Kullanım kılavuzu "büyük/küçük harf fark etmez" diyordu. İlk düzeltme de yanlıştı: KIL ile KİL aynı sayıldı, 40 farklı çiftin 40'ı birleşti.
**Kök neden:** Harf duyarsız karşılaştırma yalnız Türkçe küçültmeyle (`tr_lower`) yapılıyordu: "I" harfi "ı" oluyor, "i" ile eşit olmuyordu. Türkçe kural ASCII kodlarda yanlış ayrım üretiyordu. İlk düzeltme I, İ, ı, i harflerini tek harfe indirdi; ortak kuralın ilk yazımı buna izin veriyordu ve yalnız eşleşmesi gerekenler sınandı.
**Nasıl yakalandı:** Zor veri turu (27 Aralık 2026): 500.000 satır, depo kodu `IST-01` / `ist-01` / `IST-01 `; bağımsız hesap kırp + büyük harf + map (500.000 / 500.000).
**Düzeltme:** ShiftFlow #73: iki yazım Türkçe ya da düz küçültmede eşitse aynıdır, ikisi de varsa Türkçe okuma geçer. Eşleştir, formül aramaları, ölçütlü işlevler, `=`, BUL ve filtre aynı işlevi kullanır; 500.000 / 500.000 satır bulunur, KIL ile KİL ayrı kalır.
**Kural:** Harf farkı gözetmeyen eşleştirme Türkçe ya da düz küçültmede eşitliği arar, harfleri tek harfe indirmez (K3). Eşleştirme kuralı gevşetilirken ayrı kalması gereken çiftler de sınanır.
**Koruma:** ShiftFlow `tests/test_zor_veri_27_ara.py` (CI: `windows.yml`, `python -m pytest`). ortak: yok: karşılaştırma işlevi her projede ayrı adla; tarama kuralı `tr_lower(...) == tr_lower(...)` kalıbını güvenilir yakalayamaz.
**Türdeş:** Depoda `tr_lower` geçen 40 kadar yer tarandı, karşılaştırma yapanlar ortak işleve geçti; sıralama ve arayüz aramaları bırakıldı. Otopano eşleşme kontrolünde ve Arıza Defteri'nin kişi adında aynı durum vardı.
**Anahtar:** DÜŞEYARA, Eşleştir, büyük küçük harf, I İ ı i, tr_lower, key_fold, K3, IST-01, KIL, KİL
