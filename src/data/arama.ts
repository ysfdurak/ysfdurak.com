// Arama sonucunda görünen başlık ve açıklama: yalnız sayfadakinden farklı olması gereken sayfalar.
// Anahtar sayfanın yolu, değer <title> ile <meta description>. Sayfada görünen H1 ve metin değişmez.
// Listede olmayan sayfa kendi başlığını kullanır (Base.astro). title burada TAM yazılır; " | Yusuf Durak" eklenmez.
// Sınırlar (scripts/arama-kontrolu.mjs derlemeden sonra her sayfada denetler): başlık 30–65, açıklama 110–155 karakter.
// Kural: başlık, kişinin arama kutusuna yazacağı sözcükle başlar ya da marka adından hemen sonra onu söyler.
export interface AramaMetni {
  title?: string;
  description?: string;
}

export const ARAMA: Record<string, AramaMetni> = {
  // --- Türkçe: genel sayfalar ---
  '/tr/rota/': { title: 'Rota: projelerin güncel durumu | Yusuf Durak', description: 'Projelerimin güncel durumu: yayında, pilotta, geliştirmede ve beklemede olanlar, sıradaki fikirler ve her projenin son hareket tarihi.' },
  '/tr/rehber/': { title: 'Rehber: iş etüdü, ergonomi, İSG ve yalın | Yusuf Durak' },
  '/tr/hakkimda/': { title: 'Hakkımda: süreç ve sistem yalınlaştırma | Yusuf Durak' },
  '/tr/iletisim/': { title: 'İletişim ve geri bildirim | Yusuf Durak', description: 'İş birliği, geri bildirim ya da projeler hakkında soru için bana yazabilirsiniz. Uygulamaları kurumunuzda kullanıyorsanız haber vermeniz yeterli.' },
  '/tr/yenilikler/': { title: 'Yenilikler: yeni projeler ve rehberler | Yusuf Durak', description: 'Yeni projeler, durum değişiklikleri ve yeni Rehber yazıları tarih sırasıyla; en yenisi en üstte. RSS ile de takip edebilirsiniz.' },
  '/tr/gizlilik/': { description: 'ysfdurak.com ve uygulamalarında hangi verilerin, ne amaçla ve ne kadar süre işlendiği; verisi cihazdan hiç çıkmayan araçlar ve iletişim yolu.' },
  '/tr/nasil-calisiyorum/': { description: 'Projelerimi nasıl denediğim: güvenlik, yük ve ekran testleri, proje proje ölçüm sonuçları ve henüz yapmadıklarım.' },
  '/tr/projeler/': { title: 'Projeler: operasyon, ekip, veri ve öğrenme | Yusuf Durak', description: 'Operasyon, ekip, veri ve öğrenme için geliştirdiğim uygulamalar: Pusula, Destek Merkezi, İvme, Duruş, Kesit ve diğerleri. Çoğunu tarayıcıda deneyin.' },
  '/tr/formlar/': { title: 'Ücretsiz Excel ve PDF formları: ergonomi, İSG, iş etüdü' },
  '/tr/egitmenler/': { title: 'Eğitmenler için ücretsiz iş etüdü, ergonomi ve İSG uygulamaları' },

  // --- Türkçe: projeler ---
  '/tr/projeler/video-zaman-etudu/': { title: 'Video İş Etüdü: videodan zaman etüdü programı | Yusuf Durak' },
  '/tr/projeler/durus-ergonomi-analizi/': { title: 'Duruş: videodan REBA, RULA, OWAS ergonomi analizi' },
  '/tr/projeler/destek-merkezi/': { title: 'Destek Merkezi: bölümler arası işgücü takibi | Yusuf Durak', description: 'Bölümler arası işgücü desteğini kaydeden, karşı bölüme onaylatan ve puantajla karşılaştıran sistem; dashboard, Excel ve PDF raporlarıyla.' },
  '/tr/projeler/ivme-oneri-kaizen/': { title: 'İvme: çalışan öneri sistemi ve kaizen yazılımı | Yusuf Durak', description: 'Çalışan önerisini ön değerlendirmeden aksiyona, net kazanca, puana ve ödüle kadar tek akışta yöneten öneri ve kaizen sistemi; Türkçe ve İngilizce.' },
  '/tr/projeler/emanet/': { title: 'Emanet: kritik bilgi riski ve çapraz eğitim | Yusuf Durak' },
  '/tr/projeler/pusula/': { title: 'Pusula: Türkçe iş ve ekip takip uygulaması | Yusuf Durak', description: 'Türkçe iş ve ekip takip uygulaması: kişisel pano, ekip panosu ve termin geçmişi. Web arayüzünden ve Claude sohbetinin içinden kullanılabilir.' },
  '/tr/projeler/aday-atolyesi/': { title: 'Aday Atölyesi: mülakat ve vaka hazırlığı | Yusuf Durak' },
  '/tr/projeler/diyalog-atolyesi/': { title: 'Diyalog Atölyesi: doğru soru sorma pratiği | Yusuf Durak' },
  '/tr/projeler/tesvik-laboratuvari/': { title: 'Teşvik Laboratuvarı: prim sistemi simülatörü | Yusuf Durak' },
  '/tr/projeler/termin-olasiligi/': { title: 'Termin Olasılığı: Monte Carlo proje takvimi | Yusuf Durak' },
  '/tr/projeler/sirdas-veri-maskeleme/': { title: 'Sırdaş: yapay zekâ için veri maskeleme aracı | Yusuf Durak' },
  '/tr/projeler/kiyas/': { title: 'Kıyas: iki Excel dosyasını karşılaştırma aracı | Yusuf Durak' },
  '/tr/projeler/sorgu-haritasi/': { title: 'Sorgu Haritası: SQL sorgu analizi ve sütun kökeni' },
  '/tr/projeler/sentetik-veri-atolyesi/': { title: 'Sentetik Veri Atölyesi: Türkçe örnek veri seti üretici' },
  '/tr/projeler/shiftflow/': { title: 'ShiftFlow: Excel rapor otomasyonu programı | Yusuf Durak' },
  '/tr/projeler/butce-sapmasi/': { title: 'Bütçe Sapması: Excel bütçe raporu otomasyonu | Yusuf Durak' },
  '/tr/projeler/measure-sieve/': { title: 'Measure Sieve: Power BI kullanılmayan measure bulucu' },
  '/tr/projeler/kesit/': { title: 'Kesit: Türkçe SQL, Power BI, Python ve Excel eğitimi' },
  '/tr/projeler/ingilizce-atolyesi/': { title: 'İngilizce Atölyesi: YDS ve YÖKDİL hazırlık | Yusuf Durak', description: 'Türkçe konuşanlar için A1–C2 İngilizce öğrenme ve YDS, e-YDS, YÖKDİL hazırlık uygulaması: kelime, dilbilgisi, hikâye ve aralıklı tekrar.' },
  '/tr/projeler/kivilcim/': { title: 'Kıvılcım: 50 kısa zihin oyunu | Yusuf Durak', description: 'Telefonda ve tarayıcıda çalışan zihin oyunları: hafıza, dikkat, işlem ve strateji dahil 7 alanda 50 kısa oyun. Hesap ve reklam yok; eğlence için.' },

  // --- Türkçe: rehberler (H1 uzun kalır, arama başlığı kesilmesin) ---
  '/tr/rehber/5-neden-balik-kilcigi/': { title: '5 Neden ve balık kılçığı (Ishikawa) diyagramı: kök neden örneği' },
  '/tr/rehber/aydinlatma-olcumu-nasil-yapilir/': { title: 'Aydınlatma ölçümü nasıl yapılır? Lüks tablosu ve Excel formu' },
  '/tr/rehber/dax-calculate-nasil-kullanilir/': { title: 'DAX CALCULATE nasıl kullanılır? Filtre bağlamı ve örnekler' },
  '/tr/rehber/duseyara-nasil-yapilir/': { title: 'DÜŞEYARA nasıl yapılır? Excel formülü, örnekler, #YOK hatası' },
  '/tr/rehber/fine-kinney-risk-analizi/': { title: 'Fine-Kinney risk analizi: hesaplayıcı, tablolar, Excel örneği' },
  '/tr/rehber/fmea-nedir/': { title: 'FMEA nedir? Hata türü ve etkileri analizi, RPN hesabı, örnek' },
  '/tr/rehber/makine-durus-analizi-oee/': { title: 'Makine duruş analizi nasıl yapılır? OEE ve 6 büyük kayıp' },
  '/tr/rehber/monte-carlo-proje-suresi-tahmini/': { title: "Monte Carlo ile proje süresi tahmini: örnek ve PERT'ten farkı" },
  '/tr/rehber/mtbf-mttr-hesaplama/': { title: 'MTBF ve MTTR nasıl hesaplanır? Formül, örnek, bakım aralığı' },
  '/tr/rehber/reba-nasil-hesaplanir/': { title: 'REBA nedir, nasıl hesaplanır? Tablolar, hesaplayıcı, Excel' },
  '/tr/rehber/standart-is-kombinasyon-tablosu/': { title: 'Standart iş kombinasyon tablosu nedir? İnsan ve makine işi' },
  '/tr/rehber/star-teknigi-yetkinlik-mulakati/': { title: 'STAR tekniği nedir? Yetkinlik bazlı mülakat soruları, örnek' },
  '/tr/rehber/titresim-maruziyeti-hesaplama/': { title: 'Titreşim maruziyeti nasıl hesaplanır? A(8), el-kol, tüm vücut' },
  '/tr/rehber/zaman-etudu-video-cekimi-calisan-bilgilendirme/': { title: 'Zaman etüdü için video çekimi ve çalışan bilgilendirme şablonu' },

  // --- English: general pages ---
  '/en/': { title: 'Operations, data and decision-support tools | Yusuf Durak' },
  '/en/about/': { title: 'About: lean process and systems work | Yusuf Durak' , description: 'Process and System Leaning Executive in warehouse operations, building decision-support tools with data and software. Background and contact.' },
  '/en/guides/': { title: 'Guides: ergonomics, time study and lean | Yusuf Durak' },
  '/en/updates/': { title: 'Updates: new projects and status changes | Yusuf Durak', description: 'New projects, status changes and new engineering guides in date order, newest first. You can also follow the updates by RSS feed.' },
  '/en/roadmap/': { title: 'Roadmap: current project status | Yusuf Durak', description: 'Where my projects stand: live, in pilot, in development or on hold, the ideas up next and the date of the last activity on each one.' },
  '/en/contact/': { title: 'Contact and feedback | Yusuf Durak', description: 'Write to me about collaboration, feedback or questions on the projects. If your organisation uses one of the tools, I would be glad to hear about it.' },
  '/en/privacy/': { title: 'Privacy policy: site and apps | Yusuf Durak', description: 'Which data ysfdurak.com and its apps process, why and for how long, which tools never send your data anywhere, and how to get in touch.' },
  '/en/how-i-work/': { description: 'How I check my projects: security, load and screen tests, measured results for each project, and what I have not done yet.' },
  '/en/projects/': { title: 'Projects: operations, teamwork, data | Yusuf Durak', description: 'Apps I built for operations, teamwork, data and learning: Pusula, Destek Merkezi, İvme, Duruş, Kesit and more. Try most of them in your browser.' },
  '/en/worksheets/': { title: 'Free Excel and PDF worksheets: ergonomics, noise, time study' },

  // --- English: projects ---
  '/en/projects/video-zaman-etudu/': { title: 'Video Work Study: time study software from video | Yusuf Durak' },
  '/en/projects/durus-ergonomi-analizi/': { title: 'Duruş: REBA, RULA and OWAS ergonomics analysis from video', description: 'Assess a workstation ergonomically from video, photo or measurements with REBA, RULA, OWAS, NIOSH and KIM, with guidance on which method fits.' },
  '/en/projects/destek-merkezi/': { title: 'Destek Merkezi: workforce support tracking | Yusuf Durak' },
  '/en/projects/ivme-oneri-kaizen/': { title: 'İvme: employee suggestion and kaizen software | Yusuf Durak', description: 'An employee suggestion system that runs each idea through one workflow: review, action, net savings, scoring and reward. English and Turkish.' },
  '/en/projects/emanet/': { title: 'Emanet: key-person risk and cross-training | Yusuf Durak' },
  '/en/projects/pusula/': { title: 'Pusula: task and team tracker for operations | Yusuf Durak', description: 'A task and team tracker for operations teams with personal and team boards and due-date history, usable on the web and inside a Claude chat.' },
  '/en/projects/aday-atolyesi/': { title: 'Aday Atölyesi: interview and case practice | Yusuf Durak' },
  '/en/projects/diyalog-atolyesi/': { title: 'Diyalog Atölyesi: practise asking questions | Yusuf Durak' },
  '/en/projects/tesvik-laboratuvari/': { title: 'Incentive Lab: bonus and incentive simulator | Yusuf Durak' },
  '/en/projects/termin-olasiligi/': { title: 'Deadline Odds: Monte Carlo project schedule | Yusuf Durak' },
  '/en/projects/sirdas-veri-maskeleme/': { title: 'Sırdaş: mask your data before sending it to AI | Yusuf Durak' },
  '/en/projects/kiyas/': { title: 'Kıyas: compare two Excel files by key | Yusuf Durak' },
  '/en/projects/sorgu-haritasi/': { title: 'Query Map: SQL query analysis and column lineage' },
  '/en/projects/sentetik-veri-atolyesi/': { title: 'Synthetic Data Workshop: sample data generator' },
  '/en/projects/measure-sieve/': { title: 'Measure Sieve: find unused measures in Power BI | Yusuf Durak' },
  '/en/projects/ingilizce-atolyesi/': { title: 'İngilizce Atölyesi: English for Turkish speakers', description: 'An A1–C2 English learning app for Turkish speakers with YDS, e-YDS and YÖKDİL exam prep: vocabulary, grammar, stories and spaced repetition.' },
  '/en/projects/kivilcim/': { title: 'Kıvılcım: 50 short mind games | Yusuf Durak', description: 'Mind games for phone and browser: 50 short games in 7 areas including memory, attention, arithmetic and strategy. No account, no ads; made for fun.' },

  // --- English: guides ---
  '/en/guides/fine-kinney-risk-assessment/': { title: 'Fine-Kinney risk assessment: calculator, scales, Excel template' },
  '/en/guides/kim-lifting-holding-carrying/': { title: 'Key Indicator Method (KIM) for lifting: worksheet and example' },
  '/en/guides/kim-pushing-pulling/': { title: 'KIM pushing and pulling: score carts and pallet trucks' },
  '/en/guides/monte-carlo-project-schedule/': { title: 'Monte Carlo schedule risk analysis: PERT vs simulation, example' },
  '/en/guides/niosh-lifting-equation/': { title: 'NIOSH lifting equation: free RWL and lifting index calculator' },
  '/en/guides/8d-problem-solving/': { title: '8D problem solving: D0–D8 steps, example and free worksheet' },
  '/en/guides/noise-exposure-calculation/': { title: 'Daily noise exposure (LEX,8h): formula, example, Excel sheet' },
  '/en/guides/owas-method/': { title: 'OWAS method: posture codes, action categories, free worksheet' },
  '/en/guides/reba-assessment/': { title: 'REBA assessment: free calculator, score sheet and example' },
  '/en/guides/rula-assessment/': { title: 'RULA assessment: free Excel and PDF worksheet, with example' },
  '/en/guides/vibration-exposure-calculation/': { title: 'Daily vibration exposure A(8): hand-arm and whole-body' },
  '/en/guides/wbgt-heat-stress/': { title: 'WBGT calculator: heat stress limits by workload, with example' },
  '/en/guides/work-sampling/': { title: 'Work sampling: sample size, confidence interval and example' },
  '/en/guides/workplace-lighting-measurement/': { title: 'How to measure workplace lighting: lux levels and calculator' },
  '/en/guides/yamazumi-line-balancing/': { title: 'Yamazumi chart and line balancing: calculator and example' },
};
