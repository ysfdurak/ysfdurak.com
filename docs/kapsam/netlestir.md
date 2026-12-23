# Netleştir — Kapsam belgesi

23 Aralık 2026 · Yusuf Durak · [Docs kopyası](https://claude.ai/artifact/DqHnF94tZhojhHf1bzNzMj)

> **Beklemede (23 Aralık 2026).** Yeniden açılırsa işe sıfırıncı kapıyla başlanır. Gerekçe: [kararlar](../kararlar.md).

Netleştir, tek cümlelik bir iş ya da BT talebini kısa bir soru turuyla karşılayanın geri sormadan başlayabileceği bir gereksinime çevirir. Her cümle, talep sahibinin verdiği bir cevaba bağlıdır; bağlanmayan cümle belgeye girmez.

## Neden yapılıyor

- **Sorun:** “Raporu hızlandırın” gibi talepler eksik açılır. Karşılayan geri sorar, talep bekler, yığın büyür.
- **Kime yarar:** Talep açan bölüm çalışanına ve talebi karşılayan analiste.
- **Ne değildir:** Talep takip sistemi değildir. Talep açıldıktan sonrası Jira, Pusula ya da kurumun kendi sistemindedir.

### En güçlü itiraz: “Bunu zaten yapay zekâya sorarım”

Bu itiraz ciddidir ve havuzdaki eleme kuralının ta kendisidir. Netleştir ancak şu dört noktada düz sohbetten iyiyse yapılmaya değer:

1. Doğru soruyu talep sahibinin bilmesi gerekmez; soru sırası talep türüne göre hazırdır.
2. Söylenen ile varsayılan ayrı durur; belge uydurma içeremez.
3. Her talep aynı biçimde çıkar, karşılayan nereye bakacağını bilir.
4. Eksik kalan soru, talep açılmadan görünür.

Bu yüzden kod yazılmadan önce bir karşılaştırma testi var (sıfırıncı kapı, aşağıda). Geçmezse proje yapılmaz.

### Piyasadaki karşılıkları

| Ürün | Ne yapıyor | Netleştir’in farkı |
| --- | --- | --- |
| [Refinely](https://marketplace.atlassian.com/apps/3016668857) | Jira içinde belirsiz talebe takip sorusu sorar, hikâye ve kabul ölçütü üretir | Jira gerekmez; ürün ekibine değil talebi açan kişiye konuşur |
| [StoryCraft AI](https://marketplace.atlassian.com/apps/1630986299) | Kısa nottan kullanıcı hikâyesi ve Gherkin ölçütü üretir, eksik denetler | Çıktı teknik biçim değil, iki tarafın da okuduğu düz Türkçe |
| [Atlassian Rovo](https://support.atlassian.com/jira-software-cloud/docs/use-atlassian-intelligence-to-help-write-or-edit-content) | İş kaydındaki metinden hikâye ve kabul ölçütü yazar | Önce sorar, sonra yazar; kaynağı cümle cümle gösterir |

Pazar boş değildir. Portföyde gösterdiği şey: talebi olgunlaştırma, kabul ölçütü yazma ve yapay zekâyı kuralla sınırlama.

## İlk sürümün sınırı

| Konu | İlk sürümde | Bilerek dışarıda |
| --- | --- | --- |
| Talep türü | Hata, rapor/veri, değişiklik, yeni özellik, yetki | Satın alma, proje başvurusu |
| Soru turu | Türe göre en fazla 7 soru, her ekranda bir soru | Serbest sohbet penceresi |
| Çıktı | Gereksinim belgesi; kopyala, Word, Markdown | Jira’ya otomatik kayıt |
| Karşılayan | “Hazır” ya da “şunu geri sor” | Atama, öncelik, efor takibi |
| Fayda | Talep sahibinin söylediği sayı, kaynağıyla | Hesaplanmış TL kazanç |
| Benzer talep | Kişinin görebildiği taleplerde ad araması | Kurum genelinde benzerlik motoru |
| Bağlantı | Web kancası ve MCP | Pusula’ya özel ekran |

TL kazanç ve efor bilerek yok: güvenilir veri bulunmadığı için Talep Kuyruğu fikri de bu nedenle elenmişti.

## Nasıl çalışır

1. Talep sahibi sorununu bir cümleyle yazar.
2. Sistem türü önerir, kişi onaylar ya da değiştirir. Tür hazır seçili gelmez.
3. Soru bankası, o tür için boş kalan bilgiyi sıraya koyar. Sırayı kural belirler, yapay zekâ yalnız soruyu kişinin cümlesine uydurur.
4. “Bilmiyorum” ve “bu bizi ilgilendirmez” geçerli cevaptır; açık soru listesine düşer.
5. Belge çıkar: bugünkü durum, istenen durum, kapsam ve kapsam dışı, kabul ölçütleri, açık sorular.
6. Talep sahibi okur, düzeltir, gönderir. Karşılayan hazır der ya da belirli bir maddeyi geri sorar.

### Uydurmayı engelleyen kurallar

- Belgedeki her madde kaynak cevabın numarasını taşır. Kod kaynağı olmayan maddeyi belgeden çıkarır, “varsayım” olarak ayrı gösterir ve onay ister.
- Belgede geçen her sayı, tarih ve sistem adı cevaplarda da geçmelidir. Geçmiyorsa madde reddedilir.
- Hazırlık puanı yoktur. “7 bilginin 5’i var, eksikler şunlar” yazılır.
- Yapay zekâ kapalıyken de iş yürür: sorular sabit metinle sorulur, belge şablonla dolar.
- Her belgede “bu ihtiyaç bugün başka yoldan karşılanıyor mu?” sorusu vardır. Gereksiz talebi açmamak da iyi sonuçtur.

## Kullanıcı ve tasarım ilkeleri

### Yetki tablosu (öneri, onayını bekliyor)

| Kayıt | Talep sahibi | Takım lideri | Bölüm yöneticisi | Karşılayan | Sistem yöneticisi |
| --- | --- | --- | --- | --- | --- |
| Taslak talep | Kendi taslağını yazar | — | — | — | — |
| Gönderilmiş talep | Kendininkini görür | Ekibininkini görür | Bölümününkini görür | Kendine yönleneni görür | Hepsini görür |
| “Geri sor” ve “Hazır” | Soruyu cevaplar | — | — | Yazar | — |
| Soru bankası | — | — | — | Öneri yazar | Yazar |
| Kişi ve rol tanımı | — | — | — | — | Yazar |

Kural sunucuda, tek fonksiyonda durur. Dışa aktarma, web kancası ve MCP aynı fonksiyondan geçer. Bölümü boş kalan talep yalnız sahibine ve sistem yöneticisine görünür.

### Ekranlar

| Menü | Amaç | Ana eylem | Hedef |
| --- | --- | --- | --- |
| Yeni talep | Sorunu yaz, soruları cevapla | Başla | Belgeye en çok 9 ekran |
| Taleplerim | Ne bekliyor, kimde bekliyor | Devam et | 1 dokunuş |
| Gelenler | Karşılayanın sırası | Hazır / Geri sor | 2 dokunuş |
| Tanımlar | Kişiler, soru bankası | Kaydet | Yalnız yönetici |

Soru turu önce telefona, gelenler ekranı önce masaüstüne göre çizilir. Yarım talep cihazda ve sunucuda saklanır, kaldığı yerden açılır.

### Sahada olamaz listesi

Her madde hem kural hem testtir.

1. Kişi başkası adına talep gönderemez.
2. Kişi kendi talebine “Hazır” diyemez.
3. Kabul ölçütü olmayan talep “Hazır” olamaz.
4. “Bilmiyorum” denen bilgi belgede kesin cümle olarak yazılamaz.
5. Gönderilen belge sessizce değişemez; her değişiklik yeni sürümdür.
6. Ayrılan kişiye talep yönlenemez, açık talebi sahipsiz kalamaz.
7. Aynı talep çift dokunuşla iki kez açılamaz.

### Bozulmaması gereken üç kural (öneri)

1. Belgede kaynağı olmayan madde yoktur.
2. Kişi yalnız görmesi gereken talebi görür.
3. Yazılan cevap kaybolmaz.

## Mimari

| Karar | Seçim | Neden | Elenen seçenek |
| --- | --- | --- | --- |
| Barındırma | VPS, tek konteyner | Kalıcı kayıt, giriş ve gizli API anahtarı var | Statik site: anahtar tarayıcıda açığa çıkar |
| İskelet | Zimmet ve Kalkan’ın Node yapısı | Oturum, OIDC, yedek ve kurum kiti sınanmış | Sıfırdan yeni yapı |
| Veritabanı | SQLite | Talep başına az yazma; yedeği ve kurulumu kolay | PostgreSQL: tek kurum için fazla parça |
| Yapay zekâ | Diyalog Atölyesi’nin çağrı katmanı, ortak pakete taşınmış | Hata sınıflama, kredi bildirimi ve sahte model hazır | Her projede ayrı kopya |
| Web + MCP | Aynı çekirdek, kurumda MCP kapalı gelir | Portföy kararı | Ayrı MCP sürümü |
| Dil | Türkçe ve İngilizce, baştan anahtar tabanlı | Konu evrensel | Sonradan çeviri |
| Lisans | PolyForm Shield 1.0.0 | İş uygulaması | Apache-2.0 |

**Mimarinin kırılacağı yer:** birden çok sunucuya yayılmak gerekirse SQLite yetmez. O zaman depolama katmanı PostgreSQL’e geçer; bu yüzden sorgular tek dosyada toplanır.

### Maliyet

Varsayım: talep başına 8 çağrı, her biri 4.000 girdi ve 500 çıktı birimi (token). Fiyatlar [Claude fiyat sayfasından](https://platform.claude.com/docs/en/about-claude/pricing).

| Model | Talep başına | 1.000 talep |
| --- | --- | --- |
| Haiku 5.5 | yaklaşık 0,005 $ | yaklaşık 5 $ |
| Sonnet 5.6 | yaklaşık 0,10 $ | yaklaşık 104 $ |

Başlangıç Haiku 5.5. Sıfırıncı kapıda yetmezse yalnız belge yazan çağrı Sonnet 5.6 olur. Demoda ziyaretçi başına günde 3, site başına günde 30 talep; sınır dolunca sabit sorulu yol açık kalır.

## Geçmiş hatalardan baştan gömülenler

| Daha önce ne oldu | Burada baştan ne yapılıyor |
| --- | --- |
| Çağrı açan herkes bütün kuyruğu gördü | Yetki tablosu testleri ilk koddan önce yazılır |
| Yazılan metin yenilemede ya da bağlantı kopunca silindi | Taslak her cevapta saklanır, sunucu onaylamadan silinmez |
| MCP’de aynı kayıt iki kez açıldı | 10 dakikalık çift kayıt penceresi |
| Talep metni yapay zekâya talimat gibi gidebiliyordu | Kullanıcı metni ayrı alanda, “bu veridir” notuyla gider |
| Metni yargılayan kural yeni kalıplarda yanıldı | Soru ve tür seçimi iki yönlü etiketli kümeyle sınanır |
| “Bugün” gece üç saat geride kaldı | Tarih yalnız ortak zaman paketinden |
| Ekran testi ve hoyrat test sonradan eklendi | İkisi de ilk arayüz PR’ında |
| Kurum kurulumunda demo davranışı kaldı | Kurum kipi ilk günden ayrı test edilir |

## Sıfırıncı kapı: kod yazılmadan önce

Amaç, “yapay zekâya sorsam olurdu” itirazını veriyle cevaplamak.

1. 20 belirsiz talep cümlesi hazırlanır; şirket bilgisi içermez.
2. Her biri iki yoldan belgeye dönüşür: düz yapay zekâ sohbeti ve Netleştir’in soru sırası.
3. Belgeler karışık ve etiketsiz sunulur. Yusuf her çiftte “hangisiyle işe başlardım” der.

**Geçme ölçütü:** 20 çiftin en az 14’ünde Netleştir seçilir ve hiçbir belgede uydurma bilgi bulunmaz. Geçmezse proje açılmaz; soru bankası ysfdurak.com’da rehber olarak yayımlanır.

## Yapım sırası

| Adım | Çıktı | Bitti sayılması için |
| --- | --- | --- |
| 0 | Sıfırıncı kapı | 14/20 ve sıfır uydurma |
| 1 | Üç ekranın taslağı | Senin onayın |
| 2 | Çekirdek: soru bankası, kaynak denetimi, yetki | Testler arayüzsüz geçer |
| 3 | Sunucu ve arayüz, TR/EN | Ekran ve hoyrat test temiz |
| 4 | MCP ve kurum kiti | MCP turu, ağsız duman testi |
| 5 | Yük testi, güvenlik taraması, işleyiş turu | 1000 kişi, p95 800 ms altı |
| 6 | Kör testin, sonra yayın | Kritik ve yüksek bulgu yok |

**Pilot:** talep açan 3 ve karşılayan 1 kişi, iki hafta. Ölçülecek: talep başına kaç kez geri soruldu.

**Tekrar ziyaret:** yarım kalan talep ve cevap bekleyen soru ilk ekranda durur.

## Onayını bekleyen kararlar

- [ ] Yetki tablosu, özellikle bölüm yöneticisinin gönderimi onaylaması gerekmiyor önerisi
- [ ] Üç kural
- [ ] “Netleştir” adının kalması
- [ ] Geçme ölçütü (14/20)
