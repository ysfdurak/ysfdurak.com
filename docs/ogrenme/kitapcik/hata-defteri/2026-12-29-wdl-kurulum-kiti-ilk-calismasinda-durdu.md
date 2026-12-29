<!-- bolum: Sunucu, yük ve yayın -->
### WDL kurulum kiti ilk çalışmasında durdu
**Etiket:** proje=warehouse-decision-lab · tarih=2026-12-29 · ciddiyet=orta · bulan=ci-test · uygulanir=statik
**Nerede:** warehouse-decision-lab `tools/build.js`, ysfdurak.com `araclar/kurulum/statik_paket.py`
**Ne oldu:** İlk kurulum paketi "Ölçüm/izleme kalıntısı: wdl.html" diyerek çıkmadı. Pakette ölçüm yoktu; geri bildirim şablonunun açıklama satırında adresi geçiyordu.
**Kök neden:** Paketleyici şablonu `geri-bildirim.js` adından tanıyıp muaf tutar; WDL bütün betikleri tek HTML'e gömdüğü için tanıyamadı. Kit yalnız sürüm yayımlanırken çalıştığından ilk denemeye kadar görülmedi.
**Nasıl yakalandı:** DURUM.md değişince kit ilk kez koştu ve kırmızı oldu.
**Düzeltme:** Derleme, gömülen şablonun açıklamasını tek satıra indirir.
**Kural:** Kurulum paketi üreten depo, paketi ilk sürümden önce en az bir kez üretip dener.
**Koruma:** `warehouse-decision-lab/tools/build.js`: çıktıda ölçüm adresi varsa derleme durur (CI: `node tools/build.js`, her PR).
**Türdeş:** Statik depoların kit dosyaları tarandı: derleme adımı olan yalnız Kesit Python var, betikleri tek HTML'e gömen başka proje yok.
**Anahtar:** WDL, kurulum kiti, statik_paket, geri-bildirim, tek dosya, kalıntı
