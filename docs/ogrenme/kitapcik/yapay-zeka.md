# Yapay zekâ el kitabı

Projelerinde yapay zekâ üç farklı biçimde var: kodu yazan yardımcı (Claude), uygulamanın içinde çağrılan dil modeli (Diyalog), uygulamayı yapay zekâya açan kapı (MCP). Bir de "yapay zekâ kullanmamak" bilinçli bir karar olarak var: kural tabanlı ya da klasik makine öğrenmesi. Bu el kitabı nasıl çalıştığını ve ne zaman hangisinin seçileceğini anlatır.

## Sıfırdan: yapay zekâ, makine öğrenmesi, dil modeli

### Kavramların iç içe hali
**Ne işe yarar:** Bu kelimeler sık karıştırılır; her biri bir öncekinin alt kümesidir.
**Ağaç:** Yapay zekâ: insan zekâsı gerektiren işi yapan her sistem
- Kural tabanlı sistemler: insanın yazdığı eğer-ise kuralları
- Makine öğrenmesi: kuralı veriden öğrenen sistemler
  - Klasik yöntemler: karar ağacı, lojistik regresyon, kümeleme
  - Derin öğrenme: çok katmanlı sinir ağları
    - Büyük dil modelleri (LLM): metinle eğitilmiş çok büyük ağlar; Claude, GPT
**Anahtar:** yapay zekâ en geniş, makine öğrenmesi veriden, derin öğrenme, LLM

### Eğitim ve çıkarım
**Ne işe yarar:** Bir model iki dönemden geçer. **Eğitim:** model örneklerden (geçmiş çağrılar ve doğru ekipleri, milyonlarca metin) kalıpları öğrenir; ağır ve pahalıdır, bir kez yapılır. **Çıkarım (inference):** eğitilmiş model yeni bir girdiye cevap verir; her kullanımda olan budur. Model eğitimden sonra kendiliğinden öğrenmez; yeni bilgi için ya yeniden eğitilir ya da bilgi isteme eklenir (RAG, araç).
**Akış:** Geçmiş veri → özelliklere çevir → eğit → test verisinde ölç (doğruluk) → yeterliyse kullan → yeni çağrı gelir → tahmin (çıkarım) → zamanla veri değişir → yeniden eğit
**Senin projelerinde:** Emanet'teki Usta çağrı yönlendirme modeli geçmiş çağrılardan eğitilen klasik bir modeldir; başarısı ayrılmış test verisinde ölçülür.
**Anahtar:** eğitim bir kez, çıkarım her seferinde, test verisi, yeniden eğitim

### Dil modeli neden yanılır (halüsinasyon)?
**Ne işe yarar:** Dil modeli "bir sonraki en olası kelimeyi" üretir; doğruluğu denetleyen ayrı bir bilgi bankası yoktur. Bilmediği bir şeyi sorduğunda akıcı ama yanlış bir cevap kurabilir: uydurma kaynak, olmayan bir fonksiyon, yanlış sayı. Bu bir hata değil, yöntemin doğası.
**Karşılaştırma:** Riski azaltır: kaynak belge vermek (RAG), araçla gerçek veri çektirmek, "bilmiyorsan söyle" demek
Riski yakalar: çıktıyı testle ya da kaynakla doğrulamak, sayıları kodla hesaplatmak
Riski artırır: tarih, sayı, kişi adı, sürüm numarası, çok uzun ve belirsiz istem
**Anahtar:** olası kelime, akıcı ama yanlış, kaynak ver, doğrula

### Doğruluk nasıl ölçülür?
**Ne işe yarar:** Bir modelin "iyi" olduğu sezgiyle değil, modelin hiç görmediği ayrılmış veriyle ölçülür. Sınıflandırmada doğruluk (accuracy) yanıltıcı olabilir: verinin %90'ı tek sınıfsa her şeye o sınıf diyen model %90 doğru görünür. Bu yüzden kesinlik (precision), duyarlılık (recall) ve sınıf başına sonuçlara da bakılır.
**Sayılar:** Doğruluk = doğru tahmin / bütün tahmin; Kesinlik = "A" dediklerinden gerçekten A olan (yanlış alarm ölçüsü); Duyarlılık = gerçek A'lardan yakalanan (kaçırma ölçüsü)
**Anahtar:** ayrılmış test verisi, doğruluk yanıltır, kesinlik, duyarlılık

## Nasıl çalışır?

### Büyük dil modeli (LLM) ne yapar?
**Nerede:** Claude, GPT, Gemini gibi modeller
**Ne işe yarar:** Çok büyük miktarda metinle eğitilmiş, verilen metnin devamını kelime parçası (token) token tahmin eden bir model. "Anlama" bu tahminin çok iyi olmasından doğar: soru, bağlam ve talimatı okuyup en olası iyi cevabı üretir.
**Dikkat:** Model bilmediği şeyi de akıcı bir dille uydurabilir (halüsinasyon). Bu yüzden önemli bilgi kaynaktan doğrulanır, sayılar hesapla üretilir, model "kaynakta yoksa söyle" diye yönlendirilir.
**Akış:** Metin tokenlara bölünür → model her adımda bir sonraki tokenın olasılıklarını hesaplar → birini seçer, metne ekler → durma koşuluna kadar tekrar → cevap; bilgi bağlamda yoksa uydurabilir
**Anahtar:** token tahmini, bağlam, halüsinasyon, kaynaktan doğrula

### Token, bağlam penceresi ve maliyet
**Nerede:** API kullanımı
**Ne işe yarar:** Token metnin parçası (Türkçede kabaca bir kelime 2–3 token). Bağlam penceresi modelin tek seferde okuyabileceği toplam token. Ücret giren ve çıkan token sayısına göre; uzun belge göndermek pahalı ve yavaş.
**Senin projelerinde:** Diyalog'da ziyaretçi, site ve kanal başına günlük sınır ve Anthropic konsolunda harcama tavanı var (güvenlik temeli: maliyet saldırısına karşı).
**Anahtar:** token, bağlam penceresi, giren çıkan ücret, harcama tavanı

### İstem (prompt) yazmak
**Nerede:** Sistem istemi ve kullanıcı mesajı
**Ne işe yarar:** Modele rol, görev, kurallar, örnekler ve çıktı biçimi verilir. İyi istem: açık hedef, sınırlar ("yalnız verilen metinden"), örnek iyi ve kötü cevap, yapılandırılmış çıktı (JSON).
**Ne zaman:** Her model çağrısında; istem de kod gibi sürümlenir ve test edilir.
**Anahtar:** rol, kural, örnek, çıktı biçimi

### API ile model çağırmak
**Nerede:** Sunucu kodu; anahtar `.env`'de
**Ne işe yarar:** Uygulama modele HTTP isteği gönderir (model adı, sistem istemi, mesajlar), cevabı alır. Anahtar asla tarayıcıya gitmez: çağrı her zaman sunucudan yapılır.
**Nasıl:**
```python
import anthropic
istemci = anthropic.Anthropic()          # ANTHROPIC_API_KEY ortam değişkeninden
cevap = istemci.messages.create(
    model="claude-sonnet-5-5", max_tokens=800,
    system="Sen bir mülakat koçusun. Yalnız Türkçe cevap ver.",
    messages=[{"role": "user", "content": "Bu cevabımı değerlendir: ..."}])
print(cevap.content[0].text)
```
**Senin projelerinde:** Diyalog Atölyesi Anthropic API kullanıyor; SQLite'ta yalnız sayaçlar tutuluyor.
**Anahtar:** sunucudan çağrı, anahtar tarayıcıya gitmez, model adı, max_tokens

### Araç kullanımı ve MCP
**Nerede:** Modelin araç çağırma yeteneği
**Ne işe yarar:** Model cevap yerine "şu aracı şu girdiyle çağır" der; uygulama aracı çalıştırıp sonucu modele verir, model sonucu kullanarak cevaplar. MCP bu araçları standart biçimde sunmanın yolu.
**Senin projelerinde:** Emanet, Pusula, İvme ve Measure Sieve MCP sunucusu sunuyor; Claude bu sohbette Emanet ve Pusula araçlarını çağırabiliyor.
**Anahtar:** araç çağrısı, sonuç modele döner, MCP standart

### RAG: belgeden cevap
**Nerede:** Bilgi bankası ve doküman sohbeti uygulamaları
**Ne işe yarar:** Soruya göre ilgili belge parçaları aranır (anahtar kelime ya da gömme benzerliği), modele yalnız onlar verilir, model cevabı bu parçalardan kurar ve kaynak gösterir. Modeli yeniden eğitmeden kendi belgelerinle çalışmanın yolu.
**Alternatifler:** Modeli ince ayarla eğitmek (pahalı, bilgi güncellenince yeniden gerekir); bütün belgeyi bağlama koymak (küçük belgede basit, büyükte pahalı).
**Akış:** Belgeler parçalara bölünür → her parçanın gömme vektörü hesaplanır → soru gelir, sorunun vektörü → en yakın parçalar bulunur → modele soru + yalnız o parçalar → cevap ve kaynak gösterimi
**Anahtar:** ara sonra cevapla, kaynak göster, yeniden eğitim yok

### Gömme (embedding) ve benzerlik
**Nerede:** Arama ve benzer kayıt bulma
**Ne işe yarar:** Metni anlamını taşıyan sayı dizisine çevirir; anlamca yakın metinler yakın sayılar olur. "Yazıcı basmıyor" ile "printer çıktı vermiyor" kelimeleri ortak olmasa da benzer bulunur.
**Alternatifler:** Kelime eşleştirme (Jaccard, TF-IDF): model gerektirmez, açıklanabilir, Türkçe ek sorunu kök almayla hafifletilir.
**Senin projelerinde:** İvme benzer öneriyi kelime eşleştirmeyle buluyor (çekim eki ayırma, eş anlamlılar, TF-IDF ağırlığı); `lib/similarity.ts` arkasına şirket içi model eklenebilecek şekilde hazırlandı, model hata verirse kelime eşleştirmeye dönüyor.
**Anahtar:** anlam vektörü, yakın anlam, kelime eşleştirme alternatifi

## Ne zaman hangisi?

### Kural tabanlı, klasik makine öğrenmesi, dil modeli
**Nerede:** Mimari karar
**Ne işe yarar:** Kural tabanlı: kuralı biliyorsan en ucuz, açıklanabilir ve tutarlı yol. Klasik makine öğrenmesi (sınıflandırma, regresyon): geçmiş veriden örüntü öğrenir, hızlı ve ucuz çalışır, ölçülebilir. Dil modeli: serbest metni anlamak, üretmek, özetlemek; esnek ama pahalı, yavaş ve her seferinde biraz farklı.
**Senin projelerinde:** Emanet konu ve kişi önerisini scikit-learn ile geçmiş çağrılardan öğreniyor (klasik ML; başarısı zaman bazlı ölçülüyor). İvme'de puanlama ve ödül kurallı. Aday Atölyesi bilerek yapay zekâ çağırmıyor: aday metni modele gitmiyor, kullanıcı başına maliyet yok. Diyalog ise serbest konuşma gerektirdiği için dil modeli kullanıyor.
**Senaryo:** Mülakatçı "neden Emanet'te ChatGPT kullanmadın?" diyor. → Görev sınıflandırma: çağrı metninden konu ve kişi önermek. Geçmiş çağrılar etiketli olduğu için klasik model bunu milisaniyede, kurum içinde, ücretsiz ve ölçülebilir başarıyla yapıyor; veri dışarı çıkmıyor. Dil modeli serbest metin üretimi gerektiğinde (ör. çözüm notunu özetlemek) eklenebilir.
**Karşılaştırma:** Kural tabanlı: ucuz, açıklanabilir, tutarlı; kural bilinmeli (İvme puanlama, Measure Sieve)
Klasik makine öğrenmesi: geçmiş veriden öğrenir; hızlı, ölçülebilir; etiketli veri ister (Emanet)
Dil modeli: serbest metin anlar ve üretir; esnek; pahalı, yavaş, her seferinde biraz farklı (Diyalog)
Hiç yapay zekâ: kullanıcı metni dışarı gitmez; maliyet yok (Aday Atölyesi)
**Anahtar:** kural ucuz açıklanabilir, klasik ML ölçülebilir, LLM esnek pahalı, veri dışarı çıkmaz

### Kurum verisi ve dış yapay zekâ
**Nerede:** Kurum kararı, gizlilik
**Ne işe yarar:** Kurum verisini dış bir modele göndermek KVKK ve gizlilik sorusudur. Seçenekler: hiç göndermemek, maskeleyerek göndermek, kurumun kendi (şirket içi) modelini kullanmak, sözleşmeli kurumsal API.
**Senin projelerinde:** İvme'nin MCP'si yalnız kurumun kendi sunucusundaki yapay zekâya bağlanmak için; "önerilerin dışarı gitmemesi istemci tarafındaki karardır" diye açıkça yazıyor. Sırdaş projesi veriyi modele göndermeden önce maskeleyip sonra geri koyuyor.
**Anahtar:** KVKK, maskeleme, şirket içi model, istemci kararı

### Claude ile geliştirme: kim ne yaptı?
**Nerede:** Bütün projeler
**Ne işe yarar:** Kodu yapay zekâ yazabilir; problemi tanımlamak, kapsamı belirlemek, alan bilgisini koymak, kararları vermek, sonucu doğrulamak insanın işidir. Mülakatta bu ayrımı açıkça anlatabilmek güven verir.
**Senin projelerinde:** Proje sayfalarında "Benim rolüm ve yapım süreci" bölümü bunu yazıyor; Hâkimiyet Atölyesi de kodu bilmen için var.
**Anahtar:** problem ve karar insanda, kodu yapay zekâ, doğrulama, rolünü anlat

### Yapay zekâ çıktısını doğrulamak
**Nerede:** Her yapay zekâ kullanımı
**Ne işe yarar:** Test (kod), kaynak denetimi (belge), ölçüm (model başarısı), alan uzmanı gözü (gerçekçilik). "Yapay zekâ yazdı" bir gerekçe değildir; doğrulanmamış çıktı yayımlanmaz.
**Senin projelerinde:** Hâkimiyet sorularının her kaynağı CI'da denetleniyor; belgelerdeki sayılar yeniden ölçülüp düzeltildi (Emanet model başarısı, İvme öneri ölçeği).
**Anahtar:** test, kaynak denetimi, ölçüm, alan uzmanı

## Bizde gerçekte ne var (Aralık 2026)

Depolar tek tek açılarak yazıldı (7 Aralık 2026): hangi projede hangi tür yapay zekâ var ve neden o seçildi.

### Üç tür yapay zekâ, üç proje
**Nerede:** Emanet `emanet/ogrenme.py` · Diyalog `server/config.js` · Duruş tarayıcı kodu
**Ne işe yarar:** "Yapay zekâ" tek bir şey değil. Projelerde iş neyse ona uyan tür seçildi.
**Karşılaştırma:**
- Klasik makine öğrenmesi | Emanet | destek çağrısını geçmiş çağrılardan öğrenip yönlendirir: TF-IDF (metni sayılara çevirir) + lojistik regresyon; ucuz, açıklanabilir, sunucuda çalışır
- Dil modeli API'si | Diyalog Atölyesi | konuşma karakteri ve değerlendirici: Anthropic API, varsayılan model claude-haiku-5-5 (ortam değişkeniyle değiştirilebilir)
- Tarayıcıda görüntü modeli | Duruş | MediaPipe ile videodan duruş noktaları; görüntü bilgisayardan çıkmaz
- Claude içinde çalışan sayfa | İngilizce Atölyesi | claude.ai artifact'ı olarak çalışınca Claude'un sağladığı hızlı modeli kullanır; dışarıda bu özellik kapanır
**Dikkat:** Projelerin büyük çoğunluğu (Sorgu Haritası, Measure Sieve, Sırdaş, Kıyas…) yapay zekâ kullanmıyor; kural tabanlı. Kural, sonucu aynı girdide her zaman aynı verir ve neden öyle olduğu gösterilebilir. Yapay zekâ yalnız kuralın yetmediği yerde kullanıldı.
**Anahtar:** TF-IDF, lojistik regresyon, claude-haiku-5-5, MediaPipe, kural tabanlı önce

## Bizim yaptıklarımız: Anthropic API'yi bağlamak (Diyalog Atölyesi)

### API anahtarı, kredi ve harcama tavanı
**Nerede:** console.anthropic.com → Billing; API Keys
**Ne işe yarar:** Diyalog Atölyesi'nin sunucusu Claude API'yi çağırıyor. Hesaba 100 $ kredi yüklendi; kart eklenmedi ve otomatik yükleme kapalı bırakıldı: kredi bitince harcama kendiliğinden durur, sürpriz fatura olmaz. Anahtar `diyalog-sunucu` adıyla oluşturuldu (hangi anahtarın nerede kullanıldığı belli olsun diye), sohbete yazılmadan kurulum betiğine yapıştırıldı. Sonra konsolda harcama tavanı ve uyarı da kondu.
**Sayılar:** Ziyaretçi başına = günde en çok 3 oturum; Site toplamı = günde en çok 30 oturum; Yüklenen kredi = 100 $
**Dikkat:** Uygulamadaki sınırlar ziyaretçinin IP'sine bakıyordu; güvenlik taramasında IP'nin taklit edilebildiği ve bu sınırın aşılabildiği bulundu. Düzeltme: gerçek IP yalnız istek Cloudflare'den geliyorsa `CF-Connecting-IP` başlığından alınıyor.
**Anahtar:** kredi, kart yok, otomatik yükleme kapalı, anahtarı adlandır, harcama tavanı
