"""Yıldız Ev & Yaşam evreni: portföydeki iş uygulamalarının ortak demo verisinin tek kaynağı.

Çalıştır:  python3 sablonlar/evren/uret.py      → sablonlar/evren/evren.json
Projeler evren.json'u olduğu gibi kopyalar (bash sablonlar/evren/esitle.sh <depo>); kopya kaynağından ayrılırsa
haftalık taramadaki "kopya-sapma" kuralı uyarır. Kişi, depo, ekipman ve mağaza KODLARI kalıcıdır: bir kod değişirse
projelerdeki eski kayıtlar ona bağlı kalır, bu yüzden kod silinmez, yenisi eklenir.

Hepsi kurgudur. Satış rakamları sabit tohumla üretilir; her çalıştırmada aynı çıkar.
"""
import json, math, os, random

R = random.Random(20261218)
SURUM = "1.1.0"

SIRKET = {
    "ad": "Yıldız Ev & Yaşam", "ad_en": "Yildiz Home & Living",
    "sektor": "Ev ve yaşam perakendesi: mobilya, ev tekstili, mutfak, banyo, aydınlatma, dekorasyon",
    "sektor_en": "Home and living retail: furniture, home textiles, kitchen, bathroom, lighting, decoration",
    "merkez": "İstanbul (Ataşehir ofis)", "merkez_en": "Istanbul (Ataşehir office)",
    "para_birimi": "TRY",
}

# Depolar. Gebze ana dağıtım merkezidir (hikâyedeki koli bazlı mal kabul burada); Tuzla aktarma (cross-dock);
# Ankara ve İzmir bölge depoları. Depo Karar Odası'ndaki birleşme senaryosu Ankara + İzmir + Tuzla'dır.
DEPOLAR = [
    {"kod": "GBZ", "ad": "Gebze Ana Dağıtım Merkezi", "ad_en": "Gebze Main Distribution Centre", "sehir": "Kocaeli",
     "tur": "ana", "alan_m2": 42000, "rampa_kabul": 8, "rampa_sevk": 14, "vardiya": 3,
     "gunluk_koli_kabul": 18000, "gunluk_koli_sevk": 21000, "kabul_birimi": "koli",
     "bolgeler": ["Mal kabul", "Ana depo", "Yüksek raf", "Toplama", "Paketleme", "Sevkiyat", "İade", "Şarj alanı", "Bakım atölyesi", "Ofis katı"]},
    {"kod": "TZL", "ad": "Tuzla Aktarma Deposu", "ad_en": "Tuzla Cross-dock", "sehir": "İstanbul",
     "tur": "aktarma", "alan_m2": 9000, "rampa_kabul": 4, "rampa_sevk": 6, "vardiya": 2,
     "gunluk_koli_kabul": 6000, "gunluk_koli_sevk": 6000, "kabul_birimi": "koli",
     "bolgeler": ["Mal kabul", "Aktarma alanı", "Sevkiyat", "Şarj alanı"]},
    {"kod": "ANK", "ad": "Ankara Bölge Deposu", "ad_en": "Ankara Regional Warehouse", "sehir": "Ankara",
     "tur": "bolge", "alan_m2": 16000, "rampa_kabul": 4, "rampa_sevk": 6, "vardiya": 2,
     "gunluk_koli_kabul": 5000, "gunluk_koli_sevk": 5500, "kabul_birimi": "koli",
     "bolgeler": ["Mal kabul", "Ana depo", "Toplama", "Sevkiyat", "Şarj alanı"]},
    {"kod": "IZM", "ad": "İzmir Bölge Deposu", "ad_en": "Izmir Regional Warehouse", "sehir": "İzmir",
     "tur": "bolge", "alan_m2": 14000, "rampa_kabul": 3, "rampa_sevk": 5, "vardiya": 3,
     "gunluk_koli_kabul": 4200, "gunluk_koli_sevk": 4600, "kabul_birimi": "koli",
     "bolgeler": ["Mal kabul", "Ana depo", "Toplama", "Sevkiyat", "Şarj alanı"]},
]

VARDIYALAR = [
    {"no": 1, "ad": "1. vardiya", "ad_en": "Shift 1", "bas": "08:00", "bit": "16:00"},
    {"no": 2, "ad": "2. vardiya", "ad_en": "Shift 2", "bas": "16:00", "bit": "24:00"},
    {"no": 3, "ad": "3. vardiya", "ad_en": "Shift 3", "bas": "00:00", "bit": "08:00"},
]

# Üretim tesisleri (1.1.0). Depo değildir: depo listesini dolaşan projeler etkilenmesin diye ayrı tutulur.
TESISLER = [
    {"kod": "INF", "ad": "İnegöl Mobilya Fabrikası", "ad_en": "Inegol Furniture Plant", "sehir": "Bursa", "tur": "fabrika",
     "alan_m2": 26000, "vardiya": 2, "besledigi_depo": "GBZ",
     "bolgeler": ["Hammadde deposu", "Kesim", "Montaj hattı", "Kalite giriş", "Mamul deposu", "Bakım atölyesi"]},
]

# Kişiler: (kod, ad, ad_en, unvan, unvan_en, birim, depo, vardiya, yönetici kodu, rol etiketi)
# Rol etiketleri projeler arası ortak sözlüktür: genel_mudur, direktor, mudur, yonetici, takim_lideri, vardiya_amiri,
# uzman, teknisyen, operator, personel, magaza_muduru. Projeler kendi yetki rollerini bu etiketten türetir.
K = [
    # Genel müdürlük
    ("K-LAKSU", "Leyla Aksu", "Laura Hayes", "Genel Müdür", "General Manager", "Genel Müdürlük", "MRK", None, None, "genel_mudur"),
    ("K-ZYILDIRIM", "Zeynep Yıldırım", "Rachel Moore", "Operasyon Direktörü", "Operations Director", "Operasyon Direktörlüğü", "MRK", None, "K-LAKSU", "direktor"),
    ("K-CERGIN", "Can Ergin", "Daniel Price", "Finans ve Kontrol Müdürü", "Finance and Control Manager", "Finans ve Kontrol", "MRK", None, "K-LAKSU", "mudur"),
    ("K-PYALCIN", "Pınar Yalçın", "Hannah Lewis", "Bütçe ve Kontrol Uzmanı", "Budget and Control Specialist", "Finans ve Kontrol", "MRK", None, "K-CERGIN", "uzman"),
    ("K-SBALCI", "Seda Balcı", "Fiona Grant", "Muhasebe Uzmanı", "Accounting Specialist", "Finans ve Kontrol", "MRK", None, "K-CERGIN", "uzman"),
    ("K-HASYILDIZ", "Hasan Yıldız", "Peter Grant", "İnsan Kaynakları Müdürü", "Human Resources Manager", "İnsan Kaynakları", "MRK", None, "K-LAKSU", "mudur"),
    ("K-MCETIN", "Murat Çetin", "Ryan Foster", "İK ve Ödül Uzmanı", "HR and Rewards Specialist", "İnsan Kaynakları", "MRK", None, "K-HASYILDIZ", "uzman"),
    ("K-NTURAN", "Nazlı Turan", "Megan Ford", "Eğitim Uzmanı", "Training Specialist", "İnsan Kaynakları", "MRK", None, "K-HASYILDIZ", "uzman"),
    ("K-GSAHIN", "Gülşen Şahin", "Megan Brown", "Satın Alma Müdürü", "Purchasing Manager", "Satın Alma", "MRK", None, "K-LAKSU", "mudur"),
    ("K-EAYDIN", "Ebru Aydın", "Olivia Clark", "Satın Alma Uzmanı", "Purchasing Specialist", "Satın Alma", "MRK", None, "K-GSAHIN", "uzman"),
    ("K-KDURMUS", "Koray Durmuş", "Henry Wood", "Tedarikçi Geliştirme Uzmanı", "Supplier Development Specialist", "Satın Alma", "MRK", None, "K-GSAHIN", "uzman"),
    # Satın alma ekibi (1.1.0): satın alma ve tedarikçi geliştirme uzmanları
    ("K-ADEMIRCI", "Aylin Demirci", "Natalie Shaw", "Satın Alma Uzmanı", "Purchasing Specialist", "Satın Alma", "MRK", None, "K-GSAHIN", "uzman"),
    ("K-BTOK", "Batuhan Tok", "Owen Marsh", "Satın Alma Uzmanı", "Purchasing Specialist", "Satın Alma", "MRK", None, "K-GSAHIN", "uzman"),
    ("K-CYUCE", "Cansel Yüce", "Abigail Stone", "Tedarikçi Geliştirme Uzmanı", "Supplier Development Specialist", "Satın Alma", "MRK", None, "K-GSAHIN", "uzman"),
    ("K-DORAL", "Doğukan Oral", "Isaac Bell", "Tedarikçi Geliştirme Uzmanı", "Supplier Development Specialist", "Satın Alma", "MRK", None, "K-GSAHIN", "uzman"),
    ("K-EBAS", "Ezgi Baş", "Chloe Webb", "Tedarikçi Kalite Uzmanı", "Supplier Quality Specialist", "Satın Alma", "MRK", None, "K-GSAHIN", "uzman"),
    ("K-FKARTAL", "Ferhat Kartal", "Joel Barker", "Tedarikçi Geliştirme Uzmanı", "Supplier Development Specialist", "Satın Alma", "MRK", None, "K-GSAHIN", "uzman"),
    ("K-GSOYLU", "Gökçe Soylu", "Lily Porter", "Satın Alma Uzmanı", "Purchasing Specialist", "Satın Alma", "MRK", None, "K-GSAHIN", "uzman"),
    # Merkez süreç geliştirme (1.1.0): öneri sistemini (İvme) yürüten birim; depo süreç geliştirmecileri sahada, depo müdürüne bağlı
    ("K-AOZEN", "Arda Özen", "Mark Dalton", "Süreç Geliştirme Müdürü", "Process Improvement Manager", "Süreç Geliştirme", "MRK", None, "K-ZYILDIRIM", "mudur"),
    ("K-GTUNA", "Gül Tuna", "Ruth Spencer", "Süreç Geliştirme Uzmanı (puanlama)", "Process Improvement Specialist (scoring)", "Süreç Geliştirme", "MRK", None, "K-AOZEN", "uzman"),
    ("K-BKARAKAYA", "Berk Karakaya", "Lucas Hill", "Satış ve Mağazalar Müdürü", "Sales and Stores Manager", "Mağazalar", "MRK", None, "K-LAKSU", "mudur"),
    # Bilgi teknolojileri (BT destek + depo sistemleri). Emanet'in çağrı yönlendirmesi bu ekibe bakar.
    ("K-ACELIK", "Ayşe Çelik", "Claire Bennett", "BT Müdürü", "IT Manager", "Bilgi Teknolojileri", "MRK", None, "K-LAKSU", "mudur"),
    ("K-DAKSOY", "Deniz Aksoy", "Nathan Brooks", "BT Destek Uzmanı", "IT Support Specialist", "BT Destek", "GBZ", 1, "K-ACELIK", "uzman"),
    ("K-KAYDEMIR", "Kaan Aydemir", "Owen Carter", "BT Destek Uzmanı", "IT Support Specialist", "BT Destek", "GBZ", 1, "K-ACELIK", "uzman"),
    ("K-TDEMIR", "Tolga Demir", "Victor Hale", "Ağ Sorumlusu", "Network Lead", "BT Destek", "GBZ", 1, "K-ACELIK", "uzman"),
    ("K-SKOC", "Selin Koç", "Amy Turner", "BT Destek Uzmanı", "IT Support Specialist", "BT Destek", "GBZ", 2, "K-ACELIK", "uzman"),
    ("K-OYILDIZ", "Onur Yıldız", "Kevin Ross", "BT Destek Uzmanı", "IT Support Specialist", "BT Destek", "TZL", 2, "K-ACELIK", "uzman"),
    ("K-GARSLAN", "Gizem Arslan", "Lily Evans", "BT Destek Uzmanı", "IT Support Specialist", "BT Destek", "IZM", 3, "K-ACELIK", "uzman"),
    ("K-EKAYA", "Elif Kaya", "Sophie Adams", "WMS Uzmanı", "WMS Specialist", "Depo Sistemleri", "GBZ", 1, "K-ACELIK", "uzman"),
    ("K-MOZKAN", "Murat Özkan", "George Baker", "Entegrasyon Uzmanı", "Integration Specialist", "Depo Sistemleri", "GBZ", 1, "K-ACELIK", "uzman"),
    ("K-DGUNES", "Derya Güneş", "Chloe Ward", "WMS Uzmanı", "WMS Specialist", "Depo Sistemleri", "GBZ", 1, "K-ACELIK", "uzman"),
    ("K-ZAYDIN", "Zeynep Aydın", "Isla Morris", "WMS Uzmanı", "WMS Specialist", "Depo Sistemleri", "GBZ", 2, "K-ACELIK", "uzman"),
    ("K-ETUNCER", "Emre Tuncer", "Jacob Reid", "Raporlama Uzmanı", "Reporting Specialist", "Depo Sistemleri", "GBZ", 2, "K-ACELIK", "uzman"),
    ("K-HPOLAT", "Hakan Polat", "Ethan Cole", "WMS Uzmanı", "WMS Specialist", "Depo Sistemleri", "GBZ", 3, "K-ACELIK", "uzman"),
    # İSG ve kalite, idari işler (merkezden bütün depolara)
    ("K-ESAHIN", "Elif Şahin", "Grace Palmer", "İSG Uzmanı (B sınıfı)", "OHS Specialist (class B)", "İSG ve Kalite", "GBZ", 1, "K-NBOZKURT", "uzman"),
    ("K-VSEZER", "Volkan Sezer", "Marcus Lee", "İSG Uzmanı", "OHS Specialist", "İSG ve Kalite", "GBZ", 2, "K-NBOZKURT", "uzman"),
    ("K-EKESKIN", "Esra Keskin", "Rosie King", "Kalite Uzmanı", "Quality Specialist", "İSG ve Kalite", "GBZ", 1, "K-NBOZKURT", "uzman"),
    ("K-IACAR", "İsmail Acar", "Sam Fletcher", "Kalite Uzmanı", "Quality Specialist", "İSG ve Kalite", "GBZ", 3, "K-NBOZKURT", "uzman"),
    ("K-DAYDIN", "Deniz Aydın", "Emily Ross", "İşyeri Hekimi (dış hizmet)", "Occupational Physician (external)", "İSG ve Kalite", "GBZ", None, "K-NBOZKURT", "uzman"),
    ("K-AKARACA", "Ayşe Karaca", "Julia Hunt", "İdari İşler Uzmanı", "Facilities Specialist", "İdari İşler", "GBZ", 1, "K-NBOZKURT", "uzman"),
    ("K-MBULUT", "Mehmet Bulut", "Paul Dixon", "İdari İşler Uzmanı", "Facilities Specialist", "İdari İşler", "GBZ", 1, "K-NBOZKURT", "uzman"),
    ("K-SYAVUZ", "Sibel Yavuz", "Anna Pierce", "İdari İşler Uzmanı", "Facilities Specialist", "İdari İşler", "GBZ", 2, "K-NBOZKURT", "uzman"),
    ("K-NTAN", "Nurcan Tan", "Ruby Shaw", "İdari İşler Uzmanı", "Facilities Specialist", "İdari İşler", "GBZ", 3, "K-NBOZKURT", "uzman"),
    # Gebze Ana Dağıtım Merkezi
    ("K-NBOZKURT", "Nihat Bozkurt", "Mark Wilson", "Depo Müdürü (işveren vekili)", "Warehouse Manager (employer's representative)", "Gebze Depo Yönetimi", "GBZ", None, "K-ZYILDIRIM", "mudur"),
    ("K-DAKTAS", "Deniz Aktaş", "Alex Morgan", "Süreç Geliştirme Uzmanı", "Process Improvement Specialist", "Gebze Süreç Geliştirme", "GBZ", 1, "K-NBOZKURT", "uzman"),
    ("K-BKOSE", "Bora Köse", "Toby Fisher", "Süreç Geliştirme Uzmanı", "Process Improvement Specialist", "Gebze Süreç Geliştirme", "GBZ", 1, "K-NBOZKURT", "uzman"),
    ("K-IYAMAN", "İrem Yaman", "Kate Morris", "Süreç Geliştirme Uzmanı", "Process Improvement Specialist", "Gebze Süreç Geliştirme", "GBZ", 1, "K-NBOZKURT", "uzman"),
    ("K-GBAYKAL", "Gonca Baykal", "Zoe Harper", "Lojistik Planlama Uzmanı", "Logistics Planning Specialist", "Kapasite Planlama", "GBZ", 1, "K-NBOZKURT", "uzman"),
    ("K-OKILINC", "Ozan Kılınç", "Jason Reed", "Kapasite Planlama Uzmanı", "Capacity Planning Specialist", "Kapasite Planlama", "GBZ", 1, "K-NBOZKURT", "uzman"),
    ("K-ETUNC", "Erkan Tunç", "Simon Hall", "Mal Kabul Yöneticisi", "Goods Receipt Supervisor", "Mal Kabul", "GBZ", 1, "K-NBOZKURT", "yonetici"),
    ("K-CAVCI", "Cengiz Avcı", "Tom Walker", "Mal Kabul Takım Lideri", "Goods Receipt Team Leader", "Mal Kabul", "GBZ", 1, "K-ETUNC", "takim_lideri"),
    ("K-SKARA", "Sevgi Kara", "Emma Hughes", "Stok ve Toplama Yöneticisi", "Stock and Picking Supervisor", "Depolama ve Toplama", "GBZ", 1, "K-NBOZKURT", "yonetici"),
    ("K-KATES", "Kerem Ateş", "Ryan Cooper", "Toplama Takım Lideri", "Picking Team Leader", "Depolama ve Toplama", "GBZ", 1, "K-SKARA", "takim_lideri"),
    ("K-SUCAR", "Sinan Uçar", "Grace Hill", "Toplama Personeli", "Picker", "Depolama ve Toplama", "GBZ", 1, "K-KATES", "personel"),
    ("K-HPOLAT2", "Hatice Polat", "Noah Turner", "Toplama Personeli", "Picker", "Depolama ve Toplama", "GBZ", 1, "K-KATES", "personel"),
    ("K-BEKINCI", "Barış Ekinci", "Ella Brooks", "Toplama Personeli", "Picker", "Depolama ve Toplama", "GBZ", 1, "K-KATES", "personel"),
    ("K-HEKINCI", "Halil Ekinci", "Adam Scott", "Sevkiyat Yöneticisi", "Shipping Supervisor", "Sevkiyat", "GBZ", 1, "K-NBOZKURT", "yonetici"),
    ("K-MDURU", "Mert Duru", "Oscar Bell", "Sevkiyat Takım Lideri", "Shipping Team Leader", "Sevkiyat", "GBZ", 2, "K-HEKINCI", "takim_lideri"),
    ("K-AKOC", "Ayşe Koç", "Sarah Mitchell", "Vardiya Amiri", "Shift Supervisor", "Gebze Depo Yönetimi", "GBZ", 1, "K-NBOZKURT", "vardiya_amiri"),
    ("K-TOZTURK", "Tolga Öztürk", "James Carter", "Vardiya Amiri", "Shift Supervisor", "Gebze Depo Yönetimi", "GBZ", 2, "K-NBOZKURT", "vardiya_amiri"),
    ("K-SARSLAN", "Selin Arslan", "Laura Hughes", "Vardiya Amiri", "Shift Supervisor", "Gebze Depo Yönetimi", "GBZ", 3, "K-NBOZKURT", "vardiya_amiri"),
    ("K-EYILDIRIM", "Elif Yıldırım", "Natalie Cook", "Teknik İşler ve Bakım Şefi", "Technical Services and Maintenance Lead", "Teknik İşler ve Bakım", "GBZ", 1, "K-NBOZKURT", "yonetici"),
    ("K-MKAYA", "Murat Kaya", "Daniel Hughes", "Bakım Teknisyeni (sorter)", "Maintenance Technician (sorter)", "Teknik İşler ve Bakım", "GBZ", 1, "K-EYILDIRIM", "teknisyen"),
    ("K-SAYDIN", "Serkan Aydın", "Liam Foster", "Bakım Teknisyeni", "Maintenance Technician", "Teknik İşler ve Bakım", "GBZ", 1, "K-EYILDIRIM", "teknisyen"),
    ("K-ECELIK", "Emre Çelik", "Ben Archer", "Bakım Teknisyeni (akü)", "Maintenance Technician (batteries)", "Teknik İşler ve Bakım", "GBZ", 2, "K-EYILDIRIM", "teknisyen"),
    ("K-HYILDIZ", "Hakan Yıldız", "Joe Bishop", "Bakım Teknisyeni", "Maintenance Technician", "Teknik İşler ve Bakım", "GBZ", 2, "K-EYILDIRIM", "teknisyen"),
    ("K-ODEMIR", "Oğuz Demir", "Harry Webb", "Bakım Teknisyeni", "Maintenance Technician", "Teknik İşler ve Bakım", "GBZ", 3, "K-EYILDIRIM", "teknisyen"),
    ("K-BSAHIN", "Burak Şahin", "Tyler Grey", "Bakım Teknisyeni", "Maintenance Technician", "Teknik İşler ve Bakım", "GBZ", 1, "K-EYILDIRIM", "teknisyen"),
    ("K-UTEKIN", "Uğur Tekin", "Neil Porter", "Elektrik Teknisyeni", "Electrical Technician", "Teknik İşler ve Bakım", "GBZ", 2, "K-EYILDIRIM", "teknisyen"),
    ("K-FERDEM", "Fatih Erdem", "Colin Barnes", "Bakım Teknisyeni", "Maintenance Technician", "Teknik İşler ve Bakım", "GBZ", 3, "K-EYILDIRIM", "teknisyen"),
    ("K-STEKIN", "Şule Tekin", "Polly Marsh", "Paketleme Takım Lideri", "Packing Team Leader", "Paketleme", "GBZ", 1, "K-HEKINCI", "takim_lideri"),
    ("K-MCINAR", "Melek Çınar", "Iris Wade", "İade Sorumlusu", "Returns Lead", "İade", "GBZ", 1, "K-ETUNC", "takim_lideri"),
    # İnegöl Mobilya Fabrikası (1.1.0): şirketin kendi markalı mobilyasını üretir; Gebze'yi besler. İvme'nin Üretim Müdürlüğü.
    ("K-TGUNDOGDU", "Tamer Gündoğdu", "Michael Reed", "Fabrika Müdürü", "Plant Manager", "İnegöl Fabrika Yönetimi", "INF", None, "K-ZYILDIRIM", "mudur"),
    ("K-CAKIN", "Ceren Akın", "Sophie Ward", "Süreç Geliştirme Uzmanı", "Process Improvement Specialist", "İnegöl Süreç Geliştirme", "INF", 1, "K-TGUNDOGDU", "uzman"),
    ("K-TBULUT", "Tarık Bulut", "Adam Clarke", "Süreç Geliştirme Uzmanı (bakım)", "Process Improvement Specialist (maintenance)", "İnegöl Süreç Geliştirme", "INF", 1, "K-TGUNDOGDU", "uzman"),
    ("K-LSARI", "Levent Sarı", "Paul Hughes", "Bakım Planlama Uzmanı", "Maintenance Planning Specialist", "Bakım Onarım", "INF", 1, "K-TGUNDOGDU", "uzman"),
    ("K-YKORKMAZ", "Yavuz Korkmaz", "Simon Ellis", "Montaj Şefi", "Assembly Supervisor", "Montaj", "INF", 1, "K-TGUNDOGDU", "yonetici"),
    ("K-F01", "Recep Güler", "Dylan Ross", "Montaj Operatörü", "Assembly Operator", "Montaj", "INF", 1, "K-YKORKMAZ", "operator"),
    ("K-F02", "Aynur Bayram", "Megan Lloyd", "Montaj Operatörü", "Assembly Operator", "Montaj", "INF", 1, "K-YKORKMAZ", "operator"),
    ("K-F03", "Cemil Toprak", "Liam Carter", "Montaj Operatörü", "Assembly Operator", "Montaj", "INF", 2, "K-YKORKMAZ", "operator"),
    ("K-F04", "Songül Eren", "Amber Cole", "Montaj Operatörü", "Assembly Operator", "Montaj", "INF", 2, "K-YKORKMAZ", "operator"),
    ("K-NUYSAL", "Nermin Uysal", "Helen Pratt", "Kalite Kontrol Şefi", "Quality Control Supervisor", "Kalite Kontrol", "INF", 1, "K-TGUNDOGDU", "yonetici"),
    ("K-F05", "Bülent Akça", "Neil Owens", "Kalite Kontrol Teknisyeni", "Quality Control Technician", "Kalite Kontrol", "INF", 1, "K-NUYSAL", "teknisyen"),
    ("K-F06", "Filiz Yaman", "Julia Banks", "Kalite Kontrol Teknisyeni", "Quality Control Technician", "Kalite Kontrol", "INF", 2, "K-NUYSAL", "teknisyen"),
    ("K-F07", "Gökhan Ergün", "Martin Doyle", "Kalite Kontrol Teknisyeni", "Quality Control Technician", "Kalite Kontrol", "INF", 1, "K-NUYSAL", "teknisyen"),
    ("K-F08", "Hülya Tez", "Sarah Quinn", "Kalite Kontrol Teknisyeni", "Quality Control Technician", "Kalite Kontrol", "INF", 2, "K-NUYSAL", "teknisyen"),
    ("K-F09", "İlhan Sevinç", "Victor Lamb", "Kalite Kontrol Teknisyeni", "Quality Control Technician", "Kalite Kontrol", "INF", 1, "K-NUYSAL", "teknisyen"),
    ("K-F10", "Kübra Ay", "Tessa Lane", "Kalite Kontrol Teknisyeni", "Quality Control Technician", "Kalite Kontrol", "INF", 2, "K-NUYSAL", "teknisyen"),
    ("K-F11", "Necati Ulu", "Gavin Price", "Kalite Kontrol Teknisyeni", "Quality Control Technician", "Kalite Kontrol", "INF", 1, "K-NUYSAL", "teknisyen"),
    ("K-SDURMAZ", "Sami Durmaz", "Roger Nash", "Bakım Şefi", "Maintenance Supervisor", "Bakım Onarım", "INF", 1, "K-TGUNDOGDU", "yonetici"),
    ("K-F12", "Erdal Kocabaş", "Colin Rhodes", "Bakım Teknisyeni", "Maintenance Technician", "Bakım Onarım", "INF", 1, "K-SDURMAZ", "teknisyen"),
    ("K-F13", "Ömer Çiftçi", "Shane Murray", "Bakım Teknisyeni", "Maintenance Technician", "Bakım Onarım", "INF", 2, "K-SDURMAZ", "teknisyen"),
    ("K-F14", "Pakize Kaya", "Diane Fuller", "Bakım Teknisyeni", "Maintenance Technician", "Bakım Onarım", "INF", 1, "K-SDURMAZ", "teknisyen"),
    ("K-F15", "Reşat Yazıcı", "Glen Turner", "Bakım Teknisyeni", "Maintenance Technician", "Bakım Onarım", "INF", 2, "K-SDURMAZ", "teknisyen"),
    ("K-F16", "Tülay Bilgin", "Rosa Hart", "Bakım Teknisyeni", "Maintenance Technician", "Bakım Onarım", "INF", 1, "K-SDURMAZ", "teknisyen"),
    ("K-F17", "Vedat Ilgaz", "Brian Moss", "Bakım Teknisyeni", "Maintenance Technician", "Bakım Onarım", "INF", 2, "K-SDURMAZ", "teknisyen"),
    ("K-F18", "Yeliz Kandemir", "Nina Walsh", "Bakım Teknisyeni", "Maintenance Technician", "Bakım Onarım", "INF", 1, "K-SDURMAZ", "teknisyen"),
]
# Gebze alan personeli (Emanet'te çağrı açanlar): alanına göre takım liderine bağlı.
for kod, ad, ad_en, alan, v, yon in [
    ("K-P01", "Hüseyin Arı", "Glen Shaw", "Mal Kabul", 1, "K-CAVCI"), ("K-P02", "Gülay Sevim", "Nora Bell", "Mal Kabul", 1, "K-CAVCI"),
    ("K-P03", "Okan Taş", "Rory Quinn", "Mal Kabul", 2, "K-CAVCI"),
    ("K-P04", "Seda Kılıç", "Tara Fox", "Depolama ve Toplama", 1, "K-SKARA"), ("K-P05", "Rıza Uysal", "Dean Hart", "Depolama ve Toplama", 2, "K-SKARA"),
    ("K-P06", "Merve Çakır", "Leah Moss", "Depolama ve Toplama", 1, "K-SKARA"),
    ("K-P07", "Kadir Özer", "Evan Price", "Depolama ve Toplama", 1, "K-KATES"), ("K-P08", "Ebru Yalçın", "Cora Dale", "Depolama ve Toplama", 2, "K-KATES"),
    ("K-P09", "Taner Gök", "Wade Burns", "Depolama ve Toplama", 2, "K-KATES"),
    ("K-P10", "Aslı Duman", "Faith Lowe", "Paketleme", 1, "K-STEKIN"), ("K-P11", "Volkan Er", "Brett Cole", "Paketleme", 1, "K-STEKIN"),
    ("K-P12", "Nihan Sarı", "Daisy Hope", "Paketleme", 2, "K-STEKIN"),
    ("K-P13", "Cengiz Bal", "Kurt Mason", "Sevkiyat", 1, "K-MDURU"), ("K-P14", "Pelin Ateş", "Joy Parker", "Sevkiyat", 2, "K-MDURU"),
    ("K-P15", "Mert Kaplan", "Ted Riley", "Sevkiyat", 2, "K-MDURU"),
    ("K-P16", "Dilek Önal", "Gail Rhodes", "İade", 1, "K-MCINAR"), ("K-P17", "Serdar Kurt", "Neal Webb", "İade", 1, "K-MCINAR"),
    ("K-P18", "Buse Aksu", "Faye Dunn", "İade", 2, "K-MCINAR")]:
    K.append((kod, ad, ad_en, "Depo Personeli", "Warehouse Associate", alan, "GBZ", v, yon, "personel"))
# Gebze operatörleri: kodlar Arıza Defteri'ndeki sırayla aynı (K-O01…K-O14); vardiya amirine bağlı.
for i, (ad, ad_en, v) in enumerate([
    ("Ali Yılmaz", "Chris Taylor", 1), ("Mehmet Kurt", "Matt Jones", 1), ("Fatma Doğan", "Holly Green", 1),
    ("Kemal Aksoy", "Steve Clark", 1), ("Zeynep Polat", "Mia Wright", 1), ("Cem Öz", "Jake Harris", 2),
    ("Hüseyin Kılıç", "Luke Martin", 2), ("Gülay Erdem", "Kate Wood", 2), ("Volkan Şen", "Dan Roberts", 2),
    ("Derya Tekin", "Ellie Young", 2), ("İsmail Uçar", "Will Allen", 3), ("Rıza Bulut", "Sean King", 3),
    ("Sibel Avcı", "Jess Lane", 3), ("Okan Güler", "Rob Hunter", 3)]):
    amir = {1: "K-AKOC", 2: "K-TOZTURK", 3: "K-SARSLAN"}[v]
    K.append((f"K-O{i + 1:02d}", ad, ad_en, "Forklift ve Hat Operatörü", "Forklift and Line Operator", "Gebze Depo Operasyonu", "GBZ", v, amir, "operator"))
K += [
    # Tuzla aktarma
    ("K-ADOGAN", "Ahmet Doğan", "Chris Evans", "Aktarma Deposu Sorumlusu", "Cross-dock Lead", "Tuzla Aktarma", "TZL", None, "K-ZYILDIRIM", "mudur"),
    ("K-NCOSKUN", "Nevzat Coşkun", "Frank Miller", "Vardiya Amiri", "Shift Supervisor", "Tuzla Aktarma", "TZL", 1, "K-ADOGAN", "vardiya_amiri"),
    ("K-T01", "Yusuf Kaplan", "Toby Shaw", "Forklift Operatörü", "Forklift Operator", "Tuzla Aktarma", "TZL", 1, "K-NCOSKUN", "operator"),
    ("K-T02", "Berna Işık", "Zara Cole", "Forklift Operatörü", "Forklift Operator", "Tuzla Aktarma", "TZL", 2, "K-NCOSKUN", "operator"),
    # Ankara
    ("K-SASLAN", "Sibel Aslan", "Holly White", "Bölge Depo Müdürü", "Regional Warehouse Manager", "Ankara Depo Yönetimi", "ANK", None, "K-ZYILDIRIM", "mudur"),
    ("K-EYILMAZ", "Ebru Yılmaz", "Zoe Smith", "Süreç Geliştirme Uzmanı", "Process Improvement Specialist", "Ankara Süreç Geliştirme", "ANK", 1, "K-SASLAN", "uzman"),
    ("K-FKURT", "Fatma Kurt", "Helen Ford", "Vardiya Amiri", "Shift Supervisor", "Ankara Depo Yönetimi", "ANK", 1, "K-SASLAN", "vardiya_amiri"),
    ("K-OKOC", "Oğuz Koç", "Leo Grant", "Vardiya Amiri", "Shift Supervisor", "Ankara Depo Yönetimi", "ANK", 2, "K-SASLAN", "vardiya_amiri"),
    ("K-HSIMSEK", "Hüseyin Şimşek", "Ian Black", "Bakım Teknisyeni", "Maintenance Technician", "Ankara Depo Yönetimi", "ANK", 1, "K-SASLAN", "teknisyen"),
    ("K-A01", "Tuncay Er", "Jack Doyle", "Forklift Operatörü", "Forklift Operator", "Ankara Depo Operasyonu", "ANK", 1, "K-FKURT", "operator"),
    ("K-A02", "Gamze Ural", "Abby Stone", "Forklift Operatörü", "Forklift Operator", "Ankara Depo Operasyonu", "ANK", 2, "K-OKOC", "operator"),
    # İzmir
    ("K-EASLAN", "Ercan Aslan", "Ethan White", "Bölge Depo Müdürü", "Regional Warehouse Manager", "İzmir Depo Yönetimi", "IZM", None, "K-ZYILDIRIM", "mudur"),
    ("K-SDEMIR", "Serkan Demir", "Liam Taylor", "Süreç Geliştirme Uzmanı", "Process Improvement Specialist", "İzmir Süreç Geliştirme", "IZM", 1, "K-EASLAN", "uzman"),
    ("K-TYILDIZ", "Tuğba Yıldız", "Megan Hale", "Vardiya Amiri", "Shift Supervisor", "İzmir Depo Yönetimi", "IZM", 1, "K-EASLAN", "vardiya_amiri"),
    ("K-ACAKIR", "Alper Çakır", "Neil Barker", "Bakım Teknisyeni", "Maintenance Technician", "İzmir Depo Yönetimi", "IZM", 1, "K-EASLAN", "teknisyen"),
    ("K-I01", "Duygu Sarı", "Beth Owens", "Forklift Operatörü", "Forklift Operator", "İzmir Depo Operasyonu", "IZM", 1, "K-TYILDIZ", "operator"),
    ("K-I02", "Emre Kaplan", "Ross Murray", "Forklift Operatörü", "Forklift Operator", "İzmir Depo Operasyonu", "IZM", 2, "K-TYILDIZ", "operator"),
]

MAGAZALAR = [
    # (kod, ad, şehir, m², açılış yılı, besleyen depo, mağaza müdürü (ad, ad_en))
    ("M-KDK", "Kadıköy", "İstanbul", 2400, 2014, "TZL", ("Aslı Gök", "Nina Shaw")),
    ("M-BKY", "Bakırköy", "İstanbul", 2800, 2015, "TZL", ("Bora Ilgın", "Carl Dunn")),
    ("M-UMR", "Ümraniye", "İstanbul", 3600, 2018, "GBZ", ("Canan Ay", "Tina Webb")),
    ("M-IZT", "İzmit", "Kocaeli", 2000, 2019, "GBZ", ("Dilek Er", "Vera Holt")),
    ("M-BRS", "Nilüfer", "Bursa", 2600, 2017, "GBZ", ("Erol Tan", "Glen Pike")),
    ("M-ESK", "Tepebaşı", "Eskişehir", 1800, 2021, "ANK", ("Feride Su", "Ivy Moss")),
    ("M-CNK", "Çankaya", "Ankara", 3000, 2016, "ANK", ("Gökhan Ay", "Rhys Bond")),
    ("M-ETM", "Etimesgut", "Ankara", 2200, 2022, "ANK", ("Hale Oran", "Faye Lowe")),
    ("M-KNY", "Selçuklu", "Konya", 2000, 2023, "ANK", ("İlker Saç", "Max Frost")),
    ("M-BRN", "Bornova", "İzmir", 2700, 2016, "IZM", ("Jale Kum", "Dora Lane")),
    ("M-KSK", "Karşıyaka", "İzmir", 2100, 2020, "IZM", ("Kenan Tuz", "Hugo Vale")),
    ("M-ANT", "Muratpaşa", "Antalya", 2500, 2019, "IZM", ("Lale Ova", "Iris Kent")),
]

KATEGORILER = [
    # (kod, ad, ad_en, ortalama satış fiyatı ₺, koli başına ürün, brüt marj)
    ("MOB", "Mobilya", "Furniture", 6800, 1, 0.38),
    ("TEK", "Ev tekstili", "Home textiles", 420, 6, 0.52),
    ("MUT", "Mutfak", "Kitchen", 310, 8, 0.47),
    ("BAN", "Banyo", "Bathroom", 260, 10, 0.49),
    ("AYD", "Aydınlatma", "Lighting", 780, 4, 0.44),
    ("DEK", "Dekorasyon", "Decoration", 190, 12, 0.56),
    ("BAH", "Bahçe ve balkon", "Garden and balcony", 950, 2, 0.41),
]

TEDARIKCILER = [
    # (kod, ad, şehir, kategori, teslim günü, zamanında teslim oranı)
    ("T-ACR", "Acar Mobilya San.", "İnegöl", "MOB", 14, 0.84),
    ("T-MSK", "Masko Ahşap", "Kayseri", "MOB", 18, 0.79),
    ("T-DNZ", "Denizli Pamuk Tekstil", "Denizli", "TEK", 10, 0.91),
    ("T-BRS", "Bursa Örme Ev", "Bursa", "TEK", 9, 0.88),
    ("T-ANT", "Anatolia Cam ve Seramik", "Eskişehir", "MUT", 12, 0.86),
    ("T-ECE", "Ece Mutfak Gereçleri", "İstanbul", "MUT", 6, 0.93),
    ("T-AKV", "Akvaryus Banyo", "Bilecik", "BAN", 11, 0.87),
    ("T-ISK", "Işık Aydınlatma", "İstanbul", "AYD", 8, 0.90),
    ("T-DKR", "Dekor Atölyesi", "İzmir", "DEK", 7, 0.92),
    ("T-YSL", "Yeşil Bahçe Mobilyaları", "Antalya", "BAH", 15, 0.81),
    ("T-AMB", "Karton Ambalaj A.Ş.", "Kocaeli", "AMB", 4, 0.95),
]

# Ekipman. Gebze listesi Arıza Defteri'nin kodlarıdır (FL-01…ST-02); diğer depolar 21/31/41 ile başlar.
EKIPMAN_TIPLERI = {
    "forklift": ("Forklift", "Forklift"), "reach_truck": ("Reach truck", "Reach truck"),
    "konveyor": ("Konveyör hattı", "Conveyor line"), "sorter": ("Sorter", "Sorter"),
    "strec": ("Streç makinesi", "Stretch wrapper"), "transpalet": ("Akülü transpalet", "Electric pallet truck"),
    "kompresor": ("Kompresör", "Compressor"),
}
E = [
    ("FL-01", "forklift", "Forklift 1", "GBZ", "Mal kabul", "2017-03-01"),
    ("FL-02", "forklift", "Forklift 2", "GBZ", "Mal kabul", "2018-06-15"),
    ("FL-03", "forklift", "Forklift 3", "GBZ", "Mal kabul", "2021-02-01"),
    ("FL-04", "forklift", "Forklift 4", "GBZ", "Sevkiyat", "2019-09-10"),
    ("FL-05", "forklift", "Forklift 5", "GBZ", "Sevkiyat", "2022-04-01"),
    ("FL-06", "forklift", "Forklift 6", "GBZ", "Sevkiyat", "2023-11-20"),
    ("FL-07", "forklift", "Forklift 7", "GBZ", "Ana depo", "2016-08-01"),
    ("FL-08", "forklift", "Forklift 8", "GBZ", "Ana depo", "2024-05-06"),
    ("RT-01", "reach_truck", "Reach truck 1", "GBZ", "Yüksek raf", "2019-01-15"),
    ("RT-02", "reach_truck", "Reach truck 2", "GBZ", "Yüksek raf", "2020-07-01"),
    ("RT-03", "reach_truck", "Reach truck 3", "GBZ", "Yüksek raf", "2018-03-12"),
    ("RT-04", "reach_truck", "Reach truck 4", "GBZ", "Yüksek raf", "2023-02-01"),
    ("KV-01", "konveyor", "Konveyör hattı 1 (mal kabul)", "GBZ", "Mal kabul", "2018-01-10"),
    ("KV-02", "konveyor", "Konveyör hattı 2 (toplama)", "GBZ", "Ana depo", "2018-01-10"),
    ("KV-03", "konveyor", "Konveyör hattı 3 (sevkiyat)", "GBZ", "Sevkiyat", "2022-09-01"),
    ("SR-01", "sorter", "Sorter", "GBZ", "Sevkiyat", "2021-10-01"),
    ("ST-01", "strec", "Streç makinesi 1", "GBZ", "Sevkiyat", "2020-02-01"),
    ("ST-02", "strec", "Streç makinesi 2", "GBZ", "Sevkiyat", "2024-01-15"),
    ("TP-01", "transpalet", "Akülü transpalet 1", "GBZ", "Toplama", "2021-05-01"),
    ("TP-02", "transpalet", "Akülü transpalet 2", "GBZ", "Toplama", "2023-03-01"),
    ("TP-03", "transpalet", "Akülü transpalet 3", "GBZ", "Sevkiyat", "2024-09-01"),
    ("KP-01", "kompresor", "Kompresör", "GBZ", "Bakım atölyesi", "2015-06-01"),
    ("FL-21", "forklift", "Forklift 21", "TZL", "Aktarma alanı", "2020-04-01"),
    ("FL-22", "forklift", "Forklift 22", "TZL", "Aktarma alanı", "2023-08-01"),
    ("FL-31", "forklift", "Forklift 31", "ANK", "Mal kabul", "2016-10-01"),
    ("FL-32", "forklift", "Forklift 32", "ANK", "Sevkiyat", "2019-02-01"),
    ("RT-31", "reach_truck", "Reach truck 31", "ANK", "Ana depo", "2018-09-01"),
    ("KV-31", "konveyor", "Konveyör hattı 31", "ANK", "Toplama", "2019-02-01"),
    ("FL-41", "forklift", "Forklift 41", "IZM", "Mal kabul", "2017-05-01"),
    ("FL-42", "forklift", "Forklift 42", "IZM", "Sevkiyat", "2021-11-01"),
    ("RT-41", "reach_truck", "Reach truck 41", "IZM", "Ana depo", "2020-01-15"),
]

# Ortak olay takvimi: hikâyeler ve projelerin örnek verisi aynı olaylara bakar.
OLAYLAR = [
    {"tarih": "2026-03-09", "depo": "GBZ", "kod": "RANDEVU-0800",
     "ad": "Mal kabulde 08.00 yığılması", "ad_en": "08:00 pile-up at goods receipt",
     "ozet": "Randevu sistemi bütün tedarikçilere 08.00'i veriyor (randevuyu ayarlayan uğraşmamak için böyle yapıyor); kapıda koli yığılıyor, Mal Kabul Takım Lideri 'adamım az' diyor. Rampa sayısı sabit olduğu için sorun kişi değil kapasite.",
     "kisiler": ["K-CAVCI", "K-ETUNC", "K-NBOZKURT", "K-OKILINC"]},
    {"tarih": "2026-04-06", "depo": "GBZ", "kod": "RANDEVU-DILIM",
     "ad": "Kapasite Planlama randevuları araç tipine ve saate böldü", "ad_en": "Capacity Planning split appointments by vehicle type and time",
     "ozet": "Randevu dilimleri koli kapasitesine göre gün içine yayıldı; kapıda bekleme yarıya indi.",
     "kisiler": ["K-OKILINC", "K-DAKTAS"]},
    {"tarih": "2026-06-15", "depo": "GBZ", "kod": "SORTER-DURUS",
     "ad": "Sorter (SR-01) uzun duruşu", "ad_en": "Long sorter (SR-01) stoppage",
     "ozet": "PLC arızası Murat Kaya izindeyken çıktı; yedeği Serkan Aydın'ın sorter deneyimi azdı, onarım normalin üç katı sürdü. Tek kişiye bağımlılık görünür oldu.",
     "kisiler": ["K-MKAYA", "K-EYILDIRIM", "K-SAYDIN"]},
    {"tarih": "2026-09-01", "depo": "MRK", "kod": "BIRLESME",
     "ad": "Bölge depoları birleşme fizibilitesi başladı", "ad_en": "Regional warehouse consolidation study started",
     "ozet": "Ankara, İzmir ve Tuzla'nın tek bölge merkezinde birleşmesi; kirala, satın al, yap seçenekleri karşılaştırılıyor.",
     "kisiler": ["K-ZYILDIRIM", "K-CERGIN", "K-SASLAN", "K-EASLAN"]},
    {"tarih": "2026-11-20", "depo": "GBZ", "kod": "KASIM-ZIRVE",
     "ad": "Kasım indirimi sevkiyat zirvesi", "ad_en": "November sale shipping peak",
     "ozet": "Günlük sevkiyat normalin 1,8 katına çıktı; ek vardiya ve geçici personel.",
     "kisiler": ["K-HEKINCI", "K-MDURU", "K-NBOZKURT"]},
]

# Aylık satış (mağaza × kategori × ay). Mevsimsellik: Kasım indirimi en yüksek, Ocak en düşük; bahçe yazın.
AYLAR = [f"{y}-{m:02d}" for y in (2025, 2026) for m in range(1, 13)]
MEVSIM = {1: 0.78, 2: 0.82, 3: 0.95, 4: 1.0, 5: 1.05, 6: 1.02, 7: 0.97, 8: 0.99, 9: 1.03, 10: 1.08, 11: 1.42, 12: 1.21}
KAT_PAY = {"MOB": 0.34, "TEK": 0.17, "MUT": 0.15, "BAN": 0.08, "AYD": 0.10, "DEK": 0.11, "BAH": 0.05}


def satis():
    out = []
    for kod, _ad, _s, m2, acilis, _d, _m in MAGAZALAR:
        olcek = m2 * 1450  # m² başına aylık ciro (₺), olgun mağaza
        for ay in AYLAR:
            y, a = int(ay[:4]), int(ay[5:])
            yas = (y - acilis) + a / 12
            olgunluk = min(1.0, 0.65 + 0.12 * yas)
            buyume = 1 + 0.32 * ((y - 2025) * 12 + a - 1) / 12   # yıllık enflasyonla birlikte nominal büyüme
            for kk, _ka, _ke, fiyat, _koli, marj in KATEGORILER:
                m = MEVSIM[a]
                if kk == "BAH":
                    m = m * (1.9 if a in (4, 5, 6, 7) else 0.45 if a in (11, 12, 1, 2) else 1.0)
                ciro = olcek * KAT_PAY[kk] * m * olgunluk * buyume * R.uniform(0.93, 1.07)
                ciro = round(ciro / 1000) * 1000
                adet = max(1, round(ciro / (fiyat * buyume)))
                out.append({"ay": ay, "magaza": kod, "kategori": kk, "ciro": ciro, "adet": adet,
                            "brut_kar": round(ciro * marj / 1000) * 1000})
    return out


def uret():
    kisiler = [dict(kod=k, ad=a, ad_en=ae, unvan=u, unvan_en=ue, birim=b, depo=d, vardiya=v, yonetici=y, rol=r)
               for k, a, ae, u, ue, b, d, v, y, r in K]
    for kod, ad, sehir, m2, acilis, depo, (mm, mm_en) in MAGAZALAR:
        kisiler.append(dict(kod="K-" + kod, ad=mm, ad_en=mm_en, unvan="Mağaza Müdürü", unvan_en="Store Manager",
                            birim="Mağazalar", depo=kod, vardiya=None, yonetici="K-BKARAKAYA", rol="magaza_muduru"))
    kodlar = [k["kod"] for k in kisiler]
    assert len(set(kodlar)) == len(kodlar), "kişi kodu tekrar ediyor"
    for alan in ("ad", "ad_en"):
        adlar = [k[alan] for k in kisiler]
        tekrar = {x for x in adlar if adlar.count(x) > 1}
        assert not tekrar, f"aynı {alan}: {tekrar}"
    for k in kisiler:
        assert k["yonetici"] is None or k["yonetici"] in kodlar, k
    return {
        "_kaynak": "ysfdurak.com/sablonlar/evren/evren.json",
        "_aciklama": "Yıldız Ev & Yaşam ortak demo evreni (kurgu). Elle değiştirme: sablonlar/evren/uret.py'yi düzenle, yeniden üret, projelere esitle.sh ile kopyala.",
        "surum": SURUM,
        "sirket": SIRKET,
        "depolar": DEPOLAR,
        "tesisler": TESISLER,
        "vardiyalar": VARDIYALAR,
        "kisiler": kisiler,
        "magazalar": [dict(kod=k, ad=a, sehir=s, alan_m2=m2, acilis=ac, besleyen_depo=d, mudur="K-" + k)
                      for k, a, s, m2, ac, d, _ in MAGAZALAR],
        "kategoriler": [dict(kod=k, ad=a, ad_en=e, ort_fiyat=f, koli_basina=kb, brut_marj=m) for k, a, e, f, kb, m in KATEGORILER],
        "tedarikciler": [dict(kod=k, ad=a, sehir=s, kategori=c, teslim_gun=t, zamaninda_oran=o) for k, a, s, c, t, o in TEDARIKCILER],
        "ekipman_tipleri": {k: {"ad": a, "ad_en": e} for k, (a, e) in EKIPMAN_TIPLERI.items()},
        "ekipmanlar": [dict(kod=k, tip=t, ad=a, depo=d, bolge=b, devreye=dv) for k, t, a, d, b, dv in E],
        "olaylar": OLAYLAR,
        "satis_aylik": satis(),
    }


if __name__ == "__main__":
    yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "evren.json")
    with open(yol, "w", encoding="utf-8") as f:
        json.dump(uret(), f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(yol)
