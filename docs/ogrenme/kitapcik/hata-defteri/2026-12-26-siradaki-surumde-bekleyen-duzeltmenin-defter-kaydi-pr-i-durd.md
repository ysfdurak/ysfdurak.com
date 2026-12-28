<!-- bolum: Claude'un çalışma ortamı -->
### Sıradaki sürümde bekleyen düzeltmenin defter kaydı PR'ı durdurdu: koruyan test henüz ana dalda değil diye kırmızı
**Etiket:** proje=ysfdurak.com · tarih=2026-12-26 · ciddiyet=dusuk · bulan=ci-test · uygulanir=claude-ortami
**Nerede:** `tools/hata_defteri_canli.py` › `denetle` (depolar arası denetim, `defter-depolar` işi); ysfdurak.com#713
**Ne oldu:** Beş projedeki kip düzeltmesi sürüm düzeni gereği her projenin taslak "Sıradaki sürüm" PR'ına kondu, defter kaydı da aynı gün yazıldı. `defter-depolar` kırmızı bitti: "korumadaki test ana dalda yok". Test gerçekten ana dalda değildi, çünkü düzeltmeyle birlikte o taslak PR'da bekliyordu.
**Kök neden:** 24 Aralık'taki sürüm düzeni kararı denetime yarım işlendi: "sırada" durumu yalnız **Düzeltme** satırında tanındı. Düzeltme sıradaysa onu koruyan testin de sırada olacağı düşünülmedi; **Koruma** satırı aynı kaydı eski kuralla denetlemeye devam etti. İki kural birlikte "defter bekletilmez" ile "acil olmayan düzeltme sırada bekler" kararlarını aynı anda uygulanamaz kılıyordu.
**Nasıl yakalandı:** PR'ın `defter-depolar` işi kırmızı bitti; günlüğünde iki satır okundu.
**Düzeltme:** `denetle`, kaydın Düzeltme satırındaki PR'lardan "sırada" olanların depolarını toplar; koruyan test o depolardan birinde henüz yoksa aykırılık saymaz. PR birleşince dosya yine aranır; düzeltme başka bir depodaysa ya da PR birleşmiş ama test yoksa eskisi gibi kırmızıdır.
**Kural:** Bir karar denetime işlenirken o kararın dokunduğu her satır sorulur (burada: düzeltme sıradaysa koruması da sıradadır). Yeni bir durum (sırada, muaf, ertelendi) eklendiğinde aynı kaydı okuyan öteki denetimlerde de tanınır.
**Koruma:** `tools/test_hata_defteri_canli.py` › `test_siradaki_surumde_bekleyen_duzeltmenin_korumasi_kirmizi_degil` (sırada → temiz; birleşmiş ama test yok → kırmızı; başka depo sırada → kırmızı; `site-kontrolu.yml`). ortak: yok: araç yalnız bu depoda.
**Türdeş:** `scripts/portfoy-otomasyon-kural.mjs` ve `araclar/portfoy/kapsam.py` "Sıradaki sürüm" durumunu okumuyor (PR durumuna bakmıyorlar). Kitapçık iddia denetimi (`tools/kitapcik-iddia-kontrol.py`) ana dala bakıyor ama iddiayı kitapçık yazınca arar; kitapçık sürümle birlikte güncellendiği için aynı çakışma çıkmaz.
**Anahtar:** hata defteri, defter-depolar, sıradaki sürüm, koruma, ana dalda yok, sürüm düzeni, taslak PR
