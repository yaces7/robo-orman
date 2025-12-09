# -*- coding: utf-8 -*-
"""
Orman Koruyuculari - Oyun Konfigurasyonu
"""

# Ekran Ayarlari
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60
TITLE = "Orman Koruyuculari - Genc Orman Gonulluleri"

# Renkler
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (34, 139, 34)
DARK_GREEN = (0, 100, 0)
LIGHT_GREEN = (144, 238, 144)
BROWN = (139, 69, 19)
DARK_BROWN = (101, 67, 33)
ORANGE = (255, 140, 0)
RED = (220, 20, 60)
DARK_RED = (139, 0, 0)
BLUE = (30, 144, 255)
DARK_BLUE = (0, 0, 139)
LIGHT_BLUE = (135, 206, 235)
YELLOW = (255, 215, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
LIGHT_GRAY = (200, 200, 200)
CREAM = (255, 253, 208)
SKY_TOP = (135, 206, 235)
SKY_BOTTOM = (176, 224, 230)

# Puanlama
POINTS_CORRECT_ANSWER = 10
POINTS_ANIMAL_RESCUE = 15
POINTS_FIRE_EXTINGUISH = 20
POINTS_WRONG_ANSWER = -10
POINTS_ECO_ACTION = 25
POINTS_PERFECT_LEVEL = 50

# Türkçe ağaç isimlerini kod içindeki tiplere eşleştirme
TREE_NAME_TO_TYPE = {
    # Çam türleri
    "Kızılçam": "kizilcam",
    "Karaçam": "karacam",
    "Sarıçam": "saricam",
    # Köknar/Göknar
    "Köknar": "koknar",
    "Kafkas Köknarı": "koknar",
    "Uludağ Köknarı": "koknar",
    "Kazdağı Göknarı": "goknar",
    "Doğu Ladini": "ladin",
    "Ladin": "ladin",
    # Sedir
    "Toros Sediri": "sedir",
    "Sedir": "sedir",
    # Yapraklı ağaçlar
    "Kayın": "kayin",
    "Doğu Kayını": "kayin",
    "Meşe": "mese",
    "Kermes Meşesi": "mese",
    "Kestane": "kestane",
    "Gürgen": "gurgen",
    "Ihlamur": "ihlamur",
    "Akçaağaç": "kayin",  # Benzer görünüm
    # Akdeniz bitkileri
    "Maki": "maki",
    "Defne": "defne",
    "Sandal": "maki",
    "Sığla": "sigla",
    "Laden": "maki",
    # Diğer
    "Ardıç": "ardic",
    "Kavak": "kayin",
    "Zeytin": "maki",
    "Fıstık": "mese",
    "Antep Fıstığı": "mese"
}

# Seviye Verileri - Her orman farklı özellikler ve gerçek bilgiler
LEVELS = {
    1: {
        "name": "Köprülü Kanyon Ormanları",
        "region": "Antalya - Akdeniz",
        "description": "Türkiye'nin en uzun kanyonu boyunca uzanan kızılçam ormanları. Piknik ve rafting aktivitelerinden kaynaklanan yangın riski!",
        "bg_colors": [(45, 160, 45), (20, 100, 20)],  # Parlak yeşil - Akdeniz çam ormanı
        "sky_colors": [(135, 206, 250), (200, 230, 255)],  # Açık mavi - sıcak
        "ground_color": (180, 140, 100),  # Kumsal kahve - kanyon
        "tree_type": "pine",  # Kızılçam
        "tree_types_detail": ["Kızılçam", "Maki", "Sandal"],
        "fire_cause": "Piknik ateşi ve cam kırıkları",
        "unlock_score": 0,
        "mountain_color": (120, 150, 120),
        "special_feature": "canyon",  # Kanyon
        "forest_info": "400 yıllık selvi ağaçları ve antik Roma köprüleriyle ünlü. 2021 Manavgat yangını bu bölgeyi de etkiledi.",
        "endemic_species": ["Akdeniz Foku", "Toros Kurbağası"],
        "area_km2": 366
    },
    2: {
        "name": "Geyik Dağları Ormanları",
        "region": "Antalya-Mersin - Toroslar",
        "description": "Toros Sediri'nin ana vatanı. 3000 metreyi aşan zirvelerde yetişen kadim sedir ormanları.",
        "bg_colors": [(34, 120, 50), (15, 80, 30)],  # Koyu yeşil - sedir ormanı
        "sky_colors": [(180, 200, 220), (220, 230, 240)],  # Dağ mavisi
        "ground_color": (100, 80, 60),  # Dağ toprağı
        "tree_type": "cedar",  # Toros Sediri
        "tree_types_detail": ["Toros Sediri", "Kızılçam", "Ardıç"],
        "fire_cause": "Yıldırım düşmesi ve çoban ateşleri",
        "unlock_score": 80,
        "mountain_color": (100, 120, 100),
        "special_feature": "mountain",  # Yüksek dağ
        "forest_info": "Antik çağlardan beri gemi yapımında kullanılan efsanevi Toros Sediri burada yetişir. Anadolu Parsı'nın son yaşam alanlarından.",
        "endemic_species": ["Toros Sediri", "Anadolu Parsı", "Yaban Keçisi"],
        "area_km2": 850
    },
    3: {
        "name": "Olimpos-Beydağları Ormanları",
        "region": "Antalya - Akdeniz",
        "description": "Mitolojik Olimpos Dağı! Yanartaş'taki doğal alevler binlerce yıldır sönmeden yanıyor.",
        "bg_colors": [(50, 130, 60), (25, 90, 35)],  # Akdeniz yeşili
        "sky_colors": [(150, 180, 210), (180, 190, 200)],  # Kıyı mavisi
        "ground_color": (90, 70, 50),  # Kayalık zemin
        "tree_type": "pine",  # Kızılçam
        "tree_types_detail": ["Kızılçam", "Kermes Meşesi", "Defne", "Sandal"],
        "fire_cause": "Turistik aktiviteler ve sigara izmaritleri",
        "unlock_score": 160,
        "mountain_color": (90, 110, 90),
        "special_feature": "mythological",  # Mitolojik alan
        "forest_info": "Paris'in Truva Savaşı'nı başlatan kararı burada verdiğine inanılır. Caretta caretta kaplumbağalarının yuvalama alanı.",
        "endemic_species": ["Likya Semenderi", "Olimpos Çiğdemi"],
        "area_km2": 345
    },
    4: {
        "name": "Amanos Dağları Ormanları",
        "region": "Hatay - Güneydoğu Akdeniz",
        "description": "Defne ağacının dünyaya yayıldığı kadim ormanlar. Antik baharat yolunun geçtiği yer.",
        "bg_colors": [(60, 150, 70), (30, 110, 40)],  # Nemli yeşil
        "sky_colors": [(120, 190, 255), (170, 220, 255)],  # Temiz mavi
        "ground_color": (110, 90, 70),  # Verimli toprak
        "tree_type": "mixed",  # Karışık
        "tree_types_detail": ["Kızılçam", "Defne", "Akçaağaç", "Sığla"],
        "fire_cause": "Elektrik hatları ve tarımsal yakma",
        "unlock_score": 250,
        "mountain_color": (110, 140, 110),
        "special_feature": "historical",  # Tarihi önemi
        "forest_info": "Hitit, Roma ve Osmanlı medeniyetlerine ev sahipliği yapmış. Defne yaprağı buradan dünyaya yayıldı.",
        "endemic_species": ["Hatay Cüce Faresi", "Amanos Lalesi"],
        "area_km2": 420
    },
    5: {
        "name": "Kazdağları Ormanları",
        "region": "Çanakkale-Balıkesir - Ege",
        "description": "Kazdağı Göknarı SADECE burada yetişir! Türkiye'nin oksijen deposu. 2019'da büyük yangın yaşadı.",
        "bg_colors": [(40, 100, 50), (20, 70, 30)],  # Göknar yeşili
        "sky_colors": [(200, 150, 100), (180, 120, 80)],  # Yangın sonrası gökyüzü
        "ground_color": (80, 60, 40),  # Yanmış toprak
        "tree_type": "fir",  # Göknar
        "tree_types_detail": ["Kazdağı Göknarı", "Doğu Kayını", "Kestane"],
        "fire_cause": "Sıcak rüzgarlar ve insan aktivitesi - 2019 büyük yangını",
        "unlock_score": 350,
        "mountain_color": (80, 80, 70),
        "special_feature": "endemic",  # Endemik tür
        "forest_info": "Mitolojide Paris'in altın elmayı verdiği İda Dağı. Kazdağı Göknarı dünyada başka hiçbir yerde yetişmez!",
        "endemic_species": ["Kazdağı Göknarı", "İda Orkidesi", "Kazdağı Geyiği"],
        "area_km2": 210
    }
}

# Genişletilmiş Soru Havuzu - Her seviye için orman bazlı sorular
QUIZ_DATABASE = {
    # Seviye 1: Köprülü Kanyon - Antalya
    1: [
        {
            "question": "Köprülü Kanyon hangi ilde?",
            "options": ["İzmir", "Antalya", "Muğla"],
            "correct": 1,
            "explanation": "Köprülü Kanyon, Antalya'da Türkiye'nin en uzun kanyonudur!"
        },
        {
            "question": "Cam kırıkları ormanda ne yapar?",
            "options": ["Hiçbir şey", "Güneş ışığını odaklayıp yangın çıkarır", "Toprağı besler"],
            "correct": 1,
            "explanation": "Cam kırıkları mercek etkisi yaparak yangın başlatabilir!"
        },
        {
            "question": "Köprülü Kanyon'da hangi ağaç türü yaygın?",
            "options": ["Kayın", "Kızılçam", "Ladin"],
            "correct": 1,
            "explanation": "Akdeniz bölgesinde Kızılçam en yaygın ağaç türüdür."
        },
        {
            "question": "Orman yangınlarının yüzde kaçı insan kaynaklıdır?",
            "options": ["%50", "%70", "%90"],
            "correct": 2,
            "explanation": "Yangınların %90'ı insan kaynaklıdır. Dikkatli olmalıyız!"
        },
        {
            "question": "Piknik sonrası ne yapmalıyız?",
            "options": ["Çöpleri bırakmalı", "Ateşi söndürmeden gitmeli", "Tüm çöpleri toplayıp ateşi tamamen söndürmeliyiz"],
            "correct": 2,
            "explanation": "Piknik sonrası tüm çöpleri topla ve ateşi tamamen söndür!"
        },
        {
            "question": "Köprülü Kanyon neyle ünlü?",
            "options": ["Kayak", "Rafting ve antik köprüler", "Deniz"],
            "correct": 1,
            "explanation": "Köprülü Kanyon, rafting ve Roma dönemi köprüleriyle ünlüdür."
        },
        {
            "question": "Yangın gördüğünde ne yapmalısın?",
            "options": ["Yaklaşıp bakmalıyım", "Hemen 112'yi aramalıyım", "Beklemeliyim"],
            "correct": 1,
            "explanation": "Yangın görürsen hemen 112'yi ara ve bölgeyi terk et!"
        }
    ],
    
    # Seviye 2: Geyik Dağları - Toroslar
    2: [
        {
            "question": "Geyik Dağları hangi dağ silsilesinde?",
            "options": ["Kaçkarlar", "Toroslar", "Kazdağları"],
            "correct": 1,
            "explanation": "Geyik Dağları, Toros Dağları'nın önemli bir parçasıdır."
        },
        {
            "question": "Toros Sediri neden önemli?",
            "options": ["Hızlı büyür", "Endemik tür - sadece burada yetişir", "Ucuz odun verir"],
            "correct": 1,
            "explanation": "Toros Sediri, Türkiye'ye özgü endemik bir ağaç türüdür!"
        },
        {
            "question": "Yangın üçgeni nedir?",
            "options": ["Isı + Oksijen + Yanıcı madde", "Su + Toprak + Hava", "Ağaç + Yaprak + Dal"],
            "correct": 0,
            "explanation": "Yangın üçgeni: Isı, Oksijen ve Yanıcı madde. Birini kaldır, yangın söner!"
        },
        {
            "question": "Yıldırım düşmesi yangın çıkarabilir mi?",
            "options": ["Hayır", "Evet, doğal yangın sebebi", "Sadece şehirde"],
            "correct": 1,
            "explanation": "Yıldırım düşmesi doğal yangın sebeplerinden biridir."
        },
        {
            "question": "Geyik Dağları'nda hangi hayvan yaşar?",
            "options": ["Penguen", "Anadolu Parsı", "Kutup ayısı"],
            "correct": 1,
            "explanation": "Anadolu Parsı'nın son yaşam alanlarından biri Geyik Dağları'dır."
        },
        {
            "question": "Sıcak havalarda yangın riski neden artar?",
            "options": ["İnsanlar daha çok gezer", "Bitkiler kurur ve kolay yanar", "Hayvanlar kaçar"],
            "correct": 1,
            "explanation": "Sıcakta bitkiler kurur, nem azalır ve yangın riski artar."
        },
        {
            "question": "Çoban ateşi neden tehlikeli?",
            "options": ["Tehlikeli değil", "Kontrolsüz bırakılırsa yangın çıkarır", "Sadece koku yapar"],
            "correct": 1,
            "explanation": "Kontrolsüz bırakılan çoban ateşleri büyük yangınlara sebep olabilir!"
        }
    ],
    
    # Seviye 3: Olimpos-Beydağları
    3: [
        {
            "question": "Olimpos-Beydağları neyle ünlü?",
            "options": ["Kayak merkezi", "Yanartaş - binlerce yıldır yanan doğal alevler", "Göl"],
            "correct": 1,
            "explanation": "Yanartaş'taki doğal gaz alevleri binlerce yıldır sönmeden yanıyor!"
        },
        {
            "question": "Sigara izmariti ne kadar tehlikeli?",
            "options": ["Hiç tehlikeli değil", "Büyük yangınlara sebep olabilir", "Sadece koku yapar"],
            "correct": 1,
            "explanation": "Tek bir sigara izmariti koca bir ormanı yakabilir!"
        },
        {
            "question": "Caretta caretta nedir?",
            "options": ["Bir kuş", "Deniz kaplumbağası", "Bir çiçek"],
            "correct": 1,
            "explanation": "Caretta caretta deniz kaplumbağaları Olimpos sahillerinde yumurtlar."
        },
        {
            "question": "Turistik bölgelerde yangın riski neden yüksek?",
            "options": ["Turist yok", "İnsan aktivitesi fazla - sigara, ateş, çöp", "Hava soğuk"],
            "correct": 1,
            "explanation": "Turistik bölgelerde insan aktivitesi yangın riskini artırır."
        },
        {
            "question": "Likya Semenderi nedir?",
            "options": ["Bir balık", "Endemik bir kurbağa türü", "Bir ağaç"],
            "correct": 1,
            "explanation": "Likya Semenderi sadece bu bölgede yaşayan endemik bir türdür."
        },
        {
            "question": "Yangın sırasında kaçış yönü nasıl belirlenir?",
            "options": ["Rastgele koşulur", "Rüzgârın tersine, dumandan uzağa", "Yangına doğru"],
            "correct": 1,
            "explanation": "Rüzgârın ters yönüne, dumandan uzağa kaçılmalıdır!"
        },
        {
            "question": "Maki bitki örtüsü nedir?",
            "options": ["Yüksek ağaçlar", "Akdeniz'e özgü çalılık bitki örtüsü", "Çöl bitkileri"],
            "correct": 1,
            "explanation": "Maki, Akdeniz iklimine özgü çalılık bitki örtüsüdür."
        }
    ],
    
    # Seviye 4: Amanos Dağları - Hatay
    4: [
        {
            "question": "Amanos Dağları hangi ilde?",
            "options": ["Adana", "Hatay", "Mersin"],
            "correct": 1,
            "explanation": "Amanos Dağları Hatay ilindedir."
        },
        {
            "question": "Defne ağacı neyle ünlü?",
            "options": ["Odunu", "Yaprakları baharat olarak kullanılır", "Çiçekleri"],
            "correct": 1,
            "explanation": "Defne yaprağı dünyaca ünlü bir baharattır ve Amanos'tan yayıldı!"
        },
        {
            "question": "Elektrik hatları nasıl yangın çıkarır?",
            "options": ["Çıkarmazlar", "Kıvılcım saçarak", "Işık vererek"],
            "correct": 1,
            "explanation": "Bakımsız elektrik hatları kıvılcım saçarak yangın çıkarabilir."
        },
        {
            "question": "Ekosistemde her canlı önemli mi?",
            "options": ["Evet, hepsi birbirine bağlı", "Hayır, sadece büyük hayvanlar önemli", "Sadece ağaçlar önemli"],
            "correct": 0,
            "explanation": "Ekosistemde her canlı birbirine bağlıdır - besin zinciri!"
        },
        {
            "question": "Tarımsal yakma neden tehlikeli?",
            "options": ["Tehlikeli değil", "Kontrolden çıkıp orman yangınına dönüşebilir", "Sadece koku yapar"],
            "correct": 1,
            "explanation": "Tarımsal yakma kontrolden çıkarak büyük yangınlara sebep olabilir!"
        },
        {
            "question": "Amanos hangi medeniyetlere ev sahipliği yaptı?",
            "options": ["Sadece Osmanlı", "Hitit, Roma, Osmanlı", "Hiçbiri"],
            "correct": 1,
            "explanation": "Amanos, Hitit, Roma ve Osmanlı medeniyetlerine ev sahipliği yapmıştır."
        },
        {
            "question": "Ormanlar neden önemli?",
            "options": ["Sadece güzel görünürler", "Oksijen üretir, su döngüsünü sağlar, canlılara ev olur", "Sadece odun için"],
            "correct": 1,
            "explanation": "Ormanlar oksijen üretir, iklimi düzenler ve binlerce canlıya ev olur."
        }
    ],
    
    # Seviye 5: Kazdağları - Final Boss
    5: [
        {
            "question": "Kazdağı Göknarı neden özel?",
            "options": ["Her yerde yetişir", "Dünyada SADECE Kazdağları'nda yetişir", "Hızlı büyür"],
            "correct": 1,
            "explanation": "Kazdağı Göknarı dünyada başka hiçbir yerde yetişmeyen endemik türdür!"
        },
        {
            "question": "2019 Kazdağları yangınında ne oldu?",
            "options": ["Hiçbir şey", "Büyük tahribat - endemik türler zarar gördü", "Sadece küçük bir alan yandı"],
            "correct": 1,
            "explanation": "2019 yangını Kazdağları'nda büyük tahribata yol açtı."
        },
        {
            "question": "Kazdağları mitolojide nasıl bilinir?",
            "options": ["Olimpos", "İda Dağı - Paris'in altın elmayı verdiği yer", "Ararat"],
            "correct": 1,
            "explanation": "Kazdağları, mitolojide İda Dağı olarak bilinir ve Truva Savaşı'nın başladığı yerdir!"
        },
        {
            "question": "Yangınla mücadelede en etkili yöntem?",
            "options": ["Beklemek", "Koordineli müdahale ve yangın şeridi", "Sadece su sıkmak"],
            "correct": 1,
            "explanation": "Büyük yangınlarda koordineli çalışma ve yangın şeridi çok önemli."
        },
        {
            "question": "Türkiye'nin oksijen deposu neresi?",
            "options": ["İstanbul", "Kazdağları", "Ankara"],
            "correct": 1,
            "explanation": "Kazdağları, yoğun ormanlarıyla Türkiye'nin oksijen deposu olarak bilinir."
        },
        {
            "question": "Yangın sonrası orman nasıl iyileşir?",
            "options": ["Hemen iyileşir", "Yıllar sürer, fidanlar dikilmeli", "Hiç iyileşmez"],
            "correct": 1,
            "explanation": "Yangın sonrası iyileşme yıllar sürer, ağaçlandırma çok önemli."
        },
        {
            "question": "Orman yangınlarını önlemek için ne yapmalıyız?",
            "options": ["Hiçbir şey", "Dikkatli olmalı, çöp atmamalı, ihbar etmeliyiz", "Ormana gitmemeli"],
            "correct": 1,
            "explanation": "Dikkatli olmak, çöp atmamak ve şüpheli durumları ihbar etmek çok önemli."
        }
    ]
}

# Bilgi Kartlari
KNOWLEDGE_CARDS = [
    {"id": 1, "title": "Insan Faktoru", "text": "Orman yanginlarinin %90'i insan kaynaklidir. Kucuk bir ihmal buyuk felaketlere yol acabilir."},
    {"id": 2, "title": "Yangin Ucgeni", "text": "Yangin icin 3 sey gerekli: Isi, Oksijen, Yanici madde. Birini kaldir, yangin soner!"},
    {"id": 3, "title": "Cam Tehlikesi", "text": "Kirik camlar gunes isigini mercek gibi odaklayarak yangin cikarabilir."},
    {"id": 4, "title": "Yangin Seridi", "text": "Yangin seridi acmak, yanici maddeleri temizleyerek yanginin yayilmasini onler."},
    {"id": 5, "title": "Ruzgar Etkisi", "text": "Ruzgar yangina oksijen tasir ve alevleri hizla yayar. Ruzgarli gunler cok riskli!"},
    {"id": 6, "title": "Sigara Riski", "text": "Tek bir sigara izmariti koca bir ormani yakabilir. Asla ormana atmayin!"},
    {"id": 7, "title": "Elektrik Tehlikesi", "text": "Bakimsiz elektrik hatlari kivilcim sacarak yangin cikarabilir."},
    {"id": 8, "title": "Ekosistem", "text": "Ormandaki her canli birbirine baglidir. Bir tur yok olursa denge bozulur."},
    {"id": 9, "title": "Agac Degeri", "text": "Bir agacin yetismesi 20-50 yil surer, ama yanmasi sadece dakikalar!"},
    {"id": 10, "title": "112 Acil", "text": "Duman veya yangin gorursen hemen 112'yi ara. Erken ihbar hayat kurtarir!"},
    {"id": 11, "title": "Turkiye Ormanlari", "text": "Turkiye'nin onemli ormanlari: Manavgat, Kazdaglari, Amanos, Kozan..."},
    {"id": 12, "title": "Gonullu Gucu", "text": "Gonulluler bilinclendirme, temizlik ve erken ihbar ile buyuk fark yaratir."}
]

# Rutbeler
RANKS = [
    {"min": 400, "title": "Ormanin Bekcisi", "color": YELLOW},
    {"min": 250, "title": "Orman Kahramani", "color": ORANGE},
    {"min": 150, "title": "Orman Dostu", "color": GREEN},
    {"min": 50, "title": "Farkindali Baslangici", "color": BLUE},
    {"min": 0, "title": "Ogrenci Gonullu", "color": GRAY}
]

# ==================== TÜRKİYE HARİTASI BÖLGELERİ ====================
# Zemin haritası için Türkiye coğrafi bölgeleri
TURKEY_MAP_REGIONS = {
    "karadeniz": {
        "name": "Karadeniz Bölgesi",
        "color": (30, 120, 50),  # Koyu yeşil - yağışlı ormanlar
        "forest_density": "çok yoğun",
        "tree_types": ["Kayın", "Kestane", "Ladin", "Köknar"],
        "endemic": ["Karadeniz Geyiği", "Huş Ağacı"],
        "climate": "Nemli, yağışlı",
        "fire_risk": "düşük",
        "polygon_points": [(0.55, 0.05), (0.95, 0.05), (0.95, 0.25), (0.55, 0.25)]
    },
    "marmara": {
        "name": "Marmara Bölgesi",
        "color": (60, 140, 70),  # Orta yeşil
        "forest_density": "orta",
        "tree_types": ["Meşe", "Çam", "Kayın"],
        "endemic": ["Uludağ Köknarı"],
        "climate": "Ilıman",
        "fire_risk": "orta",
        "polygon_points": [(0.15, 0.15), (0.40, 0.15), (0.40, 0.35), (0.15, 0.35)]
    },
    "ege": {
        "name": "Ege Bölgesi",
        "color": (80, 150, 80),  # Açık yeşil
        "forest_density": "orta",
        "tree_types": ["Kızılçam", "Meşe", "Zeytin"],
        "endemic": ["Ege Papatyası"],
        "climate": "Akdeniz iklimi",
        "fire_risk": "yüksek",
        "polygon_points": [(0.05, 0.30), (0.25, 0.30), (0.25, 0.60), (0.05, 0.60)]
    },
    "akdeniz": {
        "name": "Akdeniz Bölgesi",
        "color": (100, 160, 90),  # Parlak yeşil
        "forest_density": "yoğun",
        "tree_types": ["Kızılçam", "Sedir", "Ardıç"],
        "endemic": ["Toros Sediri", "Akdeniz Fokları"],
        "climate": "Sıcak, kurak yaz",
        "fire_risk": "çok yüksek",
        "polygon_points": [(0.25, 0.55), (0.65, 0.55), (0.65, 0.75), (0.25, 0.75)]
    },
    "ic_anadolu": {
        "name": "İç Anadolu Bölgesi",
        "color": (180, 160, 100),  # Sarımsı - step
        "forest_density": "seyrek",
        "tree_types": ["Karaçam", "Ardıç"],
        "endemic": ["Anadolu Yaban Koyunu"],
        "climate": "Karasal, kurak",
        "fire_risk": "orta",
        "polygon_points": [(0.35, 0.30), (0.65, 0.30), (0.65, 0.55), (0.35, 0.55)]
    },
    "dogu_anadolu": {
        "name": "Doğu Anadolu Bölgesi",
        "color": (140, 130, 90),  # Kahverengi-yeşil
        "forest_density": "seyrek",
        "tree_types": ["Meşe", "Ardıç", "Kavak"],
        "endemic": ["Van Kedisi", "Anadolu Leoparı"],
        "climate": "Sert karasal",
        "fire_risk": "düşük",
        "polygon_points": [(0.65, 0.20), (0.95, 0.20), (0.95, 0.50), (0.65, 0.50)]
    },
    "guneydogu": {
        "name": "Güneydoğu Anadolu Bölgesi",
        "color": (170, 150, 100),  # Kumsal
        "forest_density": "çok seyrek",
        "tree_types": ["Meşe", "Fıstık", "Antep Fıstığı"],
        "endemic": ["Fırat Kaplumbağası"],
        "climate": "Sıcak, kurak",
        "fire_risk": "orta",
        "polygon_points": [(0.65, 0.50), (0.95, 0.50), (0.95, 0.75), (0.65, 0.75)]
    }
}

# ==================== GERÇEK ORMAN ALANLARI ====================
# Türkiye'nin 12 önemli orman alanı - gerçek isimler ve konumlar
# Koordinatlar harita.jpg üzerindeki şehir konumlarına göre ayarlanmıştır
# (x, y) değerleri 0-1 arasında oransal koordinatlar

IMPORTANT_FORESTS = {
    # ========== AKDENİZ TİPİ ORMANLAR (Kızılçam – Maki – Sıcak İklim) ==========
    # Türkiye'nin güney kıyı şeridi - yangın riski ÇOK YÜKSEK
    
    "koprulu_kanyon": {
        "pos": (0.36, 0.72),  # Antalya - güney kıyı
        "name": "Köprülü Kanyon",
        "region": "akdeniz",
        "level": 1,
        "province": "Antalya",
        "forest_type": "Kızılçam / Akdeniz ormanı",
        "climate": "Akdeniz - sıcak ve kurak yaz",
        "tree_types": ["Kızılçam", "Maki", "Sandal"],
        "endemic_species": ["Akdeniz Foku", "Toros Kurbağası"],
        "fire_risk": "çok yüksek",
        "fire_cause": "Piknik ateşi ve cam kırıkları",
        "famous_for": "Türkiye'nin en uzun kanyonu, rafting cenneti",
        "area_km2": 366,
        "description": "Köprüçay nehri boyunca uzanan muhteşem kanyon. Antik Roma köprüleri ve 400 yıllık selvi ağaçlarıyla ünlü. Yaz aylarında yangın riski çok yüksek!",
        "quiz_category": "A",
        "historical_fires": ["2021 Manavgat yangını bölgeyi etkiledi"]
    },
    
    "geyik_daglari": {
        "pos": (0.42, 0.68),  # Antalya-Mersin arası - Toroslar
        "name": "Geyik Dağları",
        "region": "akdeniz",
        "level": 2,
        "province": "Antalya - Mersin",
        "forest_type": "Kızılçam + Toros Sediri",
        "climate": "Akdeniz dağ iklimi",
        "tree_types": ["Kızılçam", "Toros Sediri", "Ardıç"],
        "endemic_species": ["Toros Sediri", "Anadolu Parsı", "Yaban Keçisi"],
        "fire_risk": "yüksek",
        "fire_cause": "Yıldırım düşmesi ve çoban ateşleri",
        "famous_for": "Torosların en kaliteli sedir ormanları",
        "area_km2": 850,
        "description": "3000 metreyi aşan zirveleriyle Toros Dağları'nın kalbi. Toros Sediri'nin ana vatanı. Antik çağlardan beri gemi yapımında kullanılan efsanevi ağaçlar.",
        "quiz_category": "D",
        "historical_fires": ["2008 büyük orman yangını"]
    },
    
    "beydaglari": {
        "pos": (0.30, 0.70),  # Antalya batısı - Olimpos (biraz yukarı)
        "name": "Olimpos-Beydağları",
        "region": "akdeniz",
        "level": 3,
        "province": "Antalya",
        "forest_type": "Kızılçam, maki, garig",
        "climate": "Tipik Akdeniz",
        "tree_types": ["Kızılçam", "Kermes Meşesi", "Defne", "Sandal"],
        "endemic_species": ["Likya Semenderi", "Olimpos Çiğdemi"],
        "fire_risk": "çok yüksek",
        "fire_cause": "Turistik aktiviteler ve sigara",
        "famous_for": "Yanartaş (binlerce yıldır sönen doğal alevler), antik Olimpos kenti",
        "area_km2": 345,
        "description": "Mitolojik Olimpos Dağı'nın Anadolu versiyonu. Yanartaş'taki doğal gaz alevleri binlerce yıldır yanıyor. Caretta caretta kaplumbağalarının yuvalama alanı.",
        "quiz_category": "B",
        "historical_fires": ["2016 Kumluca yangını"]
    },
    
    "amanos": {
        "pos": (0.54, 0.72),  # Hatay - güneydoğu Akdeniz
        "name": "Amanos Dağları",
        "region": "akdeniz",
        "level": 4,
        "province": "Hatay",
        "forest_type": "Nemli kızılçam, defne, maki",
        "climate": "Akdeniz - nemli versiyon",
        "tree_types": ["Kızılçam", "Defne", "Akçaağaç", "Sığla"],
        "endemic_species": ["Hatay Cüce Faresi", "Amanos Lalesi"],
        "fire_risk": "yüksek",
        "fire_cause": "Elektrik hatları ve tarımsal yakma",
        "famous_for": "Defne ağacının ana vatanı, antik baharat yolu",
        "area_km2": 420,
        "description": "Suriye sınırında yükselen kadim dağlar. Defne yaprağının dünyaya yayıldığı yer. Hitit, Roma ve Osmanlı medeniyetlerine ev sahipliği yapmış.",
        "quiz_category": "B",
        "historical_fires": ["2020 Hatay orman yangınları"]
    },
    
    # ========== KARADENİZ TİPİ ORMANLAR (Gür, nemli, sık) ==========
    # Yüksek nem, yıl boyu yağış - yangın riski DÜŞÜK
    
    "kackar": {
        "pos": (0.72, 0.26),  # Rize-Artvin - kuzeydoğu Karadeniz (biraz aşağı)
        "name": "Kaçkar Dağları",
        "region": "karadeniz",
        "level": 0,
        "province": "Rize - Artvin",
        "forest_type": "Ladin, köknar, kayın",
        "climate": "Karadeniz - çok nemli",
        "tree_types": ["Doğu Ladini", "Doğu Kayını", "Kafkas Köknarı"],
        "endemic_species": ["Kafkas Huş Tavuğu", "Kaçkar Lalesi", "Kafkas Arısı"],
        "fire_risk": "çok düşük",
        "fire_cause": "Nadiren yıldırım",
        "famous_for": "Türkiye'nin en yoğun ormanları, buzul gölleri",
        "area_km2": 520,
        "description": "4000 metreyi aşan zirveler, buzul gölleri ve Türkiye'nin en yağışlı ormanları. Yılda 2500mm yağış alır. Dağcılık ve yayla turizmi cenneti.",
        "quiz_category": "C",
        "historical_fires": []
    },
    
    "camburnu": {
        "pos": (0.58, 0.24),  # Trabzon - orta Karadeniz kıyısı (biraz aşağı)
        "name": "Çamburnu",
        "region": "karadeniz",
        "level": 0,
        "province": "Trabzon",
        "forest_type": "Ladin + kayın + gür Karadeniz ormanı",
        "climate": "Karadeniz - nemli",
        "tree_types": ["Doğu Ladini", "Doğu Kayını", "Kestane"],
        "endemic_species": ["Trabzon Hurması", "Karadeniz Geyiği"],
        "fire_risk": "düşük",
        "fire_cause": "Çok nadir",
        "famous_for": "Türkiye'nin en büyük doğal ladin ormanı",
        "area_km2": 180,
        "description": "Trabzon'un simgesi, denize uzanan yeşil burun. Doğu Ladini'nin en saf popülasyonu burada. Sisli, gizemli atmosferiyle ünlü.",
        "quiz_category": "C",
        "historical_fires": []
    },
    
    "kure_daglari": {
        "pos": (0.40, 0.18),  # Kastamonu-Bartın - batı Karadeniz
        "name": "Küre Dağları",
        "region": "karadeniz",
        "level": 0,
        "province": "Kastamonu - Bartın",
        "forest_type": "Geniş yapraklı + iğne yapraklı karışık",
        "climate": "Karadeniz geçiş",
        "tree_types": ["Kayın", "Gürgen", "Köknar", "Ihlamur"],
        "endemic_species": ["Küre Dağı Geyiği", "Sarıkuyruk"],
        "fire_risk": "düşük",
        "fire_cause": "Nadir",
        "famous_for": "UNESCO Dünya Mirası adayı, kanyon ve şelaleler",
        "area_km2": 378,
        "description": "Türkiye'nin en iyi korunmuş ormanlarından biri. Valla ve Horma kanyonları dünyaca ünlü. 4 mevsim farklı güzellik.",
        "quiz_category": "C",
        "historical_fires": []
    },
    
    "yedigoller": {
        "pos": (0.32, 0.26),  # Bolu - iç batı Karadeniz
        "name": "Yedigöller",
        "region": "karadeniz",
        "level": 0,
        "province": "Bolu",
        "forest_type": "Kayın, gürgen, meşe",
        "climate": "Karadeniz-karasal geçiş",
        "tree_types": ["Doğu Kayını", "Gürgen", "Meşe", "Kestane"],
        "endemic_species": ["Bolu Geyiği", "Anadolu Parsı"],
        "fire_risk": "düşük",
        "fire_cause": "Nadir - piknik alanları riski",
        "famous_for": "Türkiye'nin en ünlü milli parkı, 7 göl",
        "area_km2": 165,
        "description": "Heyelanla oluşmuş 7 göl ve muhteşem sonbahar renkleri. Türkiye'nin en çok ziyaret edilen milli parkı. Fotoğrafçıların cenneti.",
        "quiz_category": "C",
        "historical_fires": []
    },
    
    # ========== YÜKSEK RAKIM - KARASAL TİP ORMANLAR ==========
    # Sert iklim, iğne yapraklı ağırlık
    
    "sarikamis": {
        "pos": (0.82, 0.28),  # Kars - kuzeydoğu Anadolu
        "name": "Sarıkamış Sarıçam",
        "region": "dogu_anadolu",
        "level": 0,
        "province": "Kars",
        "forest_type": "Sarıçam",
        "climate": "Sert karasal - çok soğuk kış",
        "tree_types": ["Sarıçam"],
        "endemic_species": ["Anadolu Yaban Koyunu", "Turna"],
        "fire_risk": "düşük",
        "fire_cause": "Çok nadir",
        "famous_for": "Türkiye'nin en büyük sarıçam ormanı, kayak merkezi",
        "area_km2": 260,
        "description": "Deniz seviyesinden 2500m yükseklikte, -40°C'ye düşen kışlar. Sarıçam ağaçlarının dev boyutlara ulaştığı nadir ekosistem. Kış sporları merkezi.",
        "quiz_category": "C",
        "historical_fires": []
    },
    
    "ilgaz": {
        "pos": (0.38, 0.26),  # Çankırı-Kastamonu arası
        "name": "Ilgaz Dağları",
        "region": "ic_anadolu",
        "level": 0,
        "province": "Çankırı - Kastamonu",
        "forest_type": "Köknar + karaçam",
        "climate": "Karasal + yüksek rakım",
        "tree_types": ["Uludağ Köknarı", "Karaçam", "Sarıçam"],
        "endemic_species": ["Uludağ Köknarı", "Ilgaz Menekşesi"],
        "fire_risk": "orta",
        "fire_cause": "Yıldırım ve piknik",
        "famous_for": "Milli park, kayak merkezi, endemik köknar",
        "area_km2": 115,
        "description": "Karadeniz ile İç Anadolu arasında doğal sınır. Uludağ Köknarı'nın önemli yaşam alanı. Kış turizmi ve doğa yürüyüşü.",
        "quiz_category": "C",
        "historical_fires": ["2012 orman yangını"]
    },
    
    # ========== EGE TİPİ ORMANLAR ==========
    # Akdeniz'in hafif daha serin versiyonu
    
    "kazdaglari": {
        "pos": (0.14, 0.34),  # Çanakkale-Balıkesir - kuzeybatı Ege (biraz aşağı)
        "name": "Kazdağları",
        "region": "ege",
        "level": 5,
        "province": "Çanakkale - Balıkesir",
        "forest_type": "Kazdağı Göknarı + kayın",
        "climate": "Ege-Marmara geçişi",
        "tree_types": ["Kazdağı Göknarı", "Doğu Kayını", "Kestane"],
        "endemic_species": ["Kazdağı Göknarı", "İda Orkidesi", "Kazdağı Geyiği"],
        "fire_risk": "yüksek",
        "fire_cause": "Sıcak rüzgarlar ve insan aktivitesi",
        "famous_for": "Endemik Kazdağı Göknarı, mitolojik İda Dağı, oksijen deposu",
        "area_km2": 210,
        "description": "Mitolojide Paris'in altın elmayı verdiği yer. Kazdağı Göknarı SADECE burada yetişir! Türkiye'nin oksijen deposu olarak bilinir. 2019'da büyük yangın yaşadı.",
        "quiz_category": "A",
        "historical_fires": ["2019 Kazdağları yangını - büyük tahribat"]
    },
    
    "spil_dagi": {
        "pos": (0.18, 0.46),  # Manisa - iç Ege
        "name": "Spil Dağı",
        "region": "ege",
        "level": 0,
        "province": "Manisa",
        "forest_type": "Kızılçam + karaçam",
        "climate": "Ege - ılıman",
        "tree_types": ["Kızılçam", "Karaçam", "Meşe", "Laden"],
        "endemic_species": ["Manisa Lalesi", "Spil Sümbülü"],
        "fire_risk": "yüksek",
        "fire_cause": "Piknik ve tarımsal yakma",
        "famous_for": "Manisa Lalesi festivali, şifalı bitkiler",
        "area_km2": 68,
        "description": "Osmanlı döneminden beri koruma altında. Manisa Lalesi'nin tek doğal yaşam alanı. Mesir macunu festivalinin yapıldığı tarihi dağ.",
        "quiz_category": "D",
        "historical_fires": ["2017 orman yangını"]
    }
}

# Orman tipleri açıklamaları (quiz ve bilgi kartları için)
FOREST_TYPE_INFO = {
    "akdeniz": {
        "name": "Akdeniz Tipi Orman",
        "description": "Sıcak, kurak yazlar ve ılık, yağışlı kışlar. Kızılçam ve maki bitki örtüsü hakim.",
        "fire_risk": "ÇOK YÜKSEK - Yaz aylarında aşırı kuru",
        "main_trees": ["Kızılçam", "Maki", "Defne", "Zeytin"],
        "characteristics": "Kalın kabuklu, yangına dayanıklı ağaçlar evrimleşmiş"
    },
    "karadeniz": {
        "name": "Karadeniz Tipi Orman",
        "description": "Yıl boyu yağışlı, nemli iklim. Gür, sık ormanlar.",
        "fire_risk": "DÜŞÜK - Sürekli nem",
        "main_trees": ["Ladin", "Kayın", "Köknar", "Kestane"],
        "characteristics": "Türkiye'nin en yoğun ormanları, yılda 2000mm+ yağış"
    },
    "karasal": {
        "name": "Karasal/Yüksek Rakım Ormanı",
        "description": "Sert kışlar, sıcak yazlar. İğne yapraklı ağaçlar hakim.",
        "fire_risk": "ORTA - Kuru yaz dönemleri",
        "main_trees": ["Sarıçam", "Karaçam", "Ardıç"],
        "characteristics": "Soğuğa dayanıklı türler, yavaş büyüme"
    },
    "ege": {
        "name": "Ege Tipi Orman",
        "description": "Akdeniz'in biraz daha serin versiyonu. Geçiş iklimi.",
        "fire_risk": "YÜKSEK - Yaz kuraklığı",
        "main_trees": ["Kızılçam", "Karaçam", "Meşe", "Kestane"],
        "characteristics": "Endemik türler açısından zengin"
    }
}

# ==================== EĞİTİCİ İÇERİK - BÖLÜM A: Yangın Bilgi Düzeyi ====================
FIRE_KNOWLEDGE_QUIZ = [
    {
        "question": "Orman yangınlarının en sık hangi sebeplerle oluştuğunu biliyor musun?",
        "options": ["Yıldırım düşmesi", "İnsan kaynaklı (piknik, sigara, cam)", "Volkanik aktivite"],
        "correct": 1,
        "category": "A",
        "explanation": "Yangınların %90'ından fazlası insan kaynaklıdır: piknik ateşi, sigara, cam kırıkları..."
    },
    {
        "question": "İnsan kaynaklı yangınların oranı nedir?",
        "options": ["%50 civarı", "%70 civarı", "%90'dan fazla"],
        "correct": 2,
        "category": "A",
        "explanation": "Orman yangınlarının %90'dan fazlası insan kaynaklıdır!"
    },
    {
        "question": "Rüzgâr yangının yayılmasını nasıl etkiler?",
        "options": ["Yavaşlatır", "Hızlandırır ve yayar", "Hiç etkilemez"],
        "correct": 1,
        "category": "A",
        "explanation": "Rüzgâr yangına oksijen taşır ve alevleri hızla yayar!"
    },
    {
        "question": "Yangın sırasında dumanın yönü neden önemli?",
        "options": ["Önemli değil", "Kaçış yönünü belirler", "Sadece görüntü için"],
        "correct": 1,
        "category": "A",
        "explanation": "Duman yönü kaçış rotasını belirler - rüzgâr yönünün tersine kaçılmalı!"
    },
    {
        "question": "Yangın söndürmede su dışında hangi yöntemler kullanılır?",
        "options": ["Sadece su yeterli", "Köpük, toprak, yangın şeridi", "Bekleme"],
        "correct": 1,
        "category": "A",
        "explanation": "Su, köpük, toprak örtme ve yangın şeridi açma gibi teknikler kullanılır."
    }
]

# ==================== EĞİTİCİ İÇERİK - BÖLÜM B: Davranış ve Farkındalık ====================
BEHAVIOR_AWARENESS_QUIZ = [
    {
        "question": "Ormanda ateş yakmanın tehlikeli olduğunu biliyor musun?",
        "options": ["Hayır, sorun yok", "Evet, izinsiz ateş yakmak yasak ve tehlikeli", "Sadece yağmurda tehlikeli"],
        "correct": 1,
        "category": "B",
        "explanation": "Ormanda izinsiz ateş yakmak hem yasak hem de çok tehlikelidir!"
    },
    {
        "question": "Piknik sonrası çöp bırakmak yangına yol açabilir mi?",
        "options": ["Hayır, çöpler zararsız", "Evet, cam ve plastik yangın çıkarabilir", "Sadece kağıt tehlikeli"],
        "correct": 1,
        "category": "B",
        "explanation": "Cam kırıkları mercek etkisi yapar, plastik kolay yanar - çöp bırakmayın!"
    },
    {
        "question": "Ormanda cam bardak bırakmak neden tehlikeli?",
        "options": ["Sadece çirkin görünür", "Güneş ışığını odaklayıp yangın çıkarabilir", "Tehlikeli değil"],
        "correct": 1,
        "category": "B",
        "explanation": "Cam, güneş ışığını mercek gibi odaklayarak yangın başlatabilir!"
    },
    {
        "question": "Tehlike gördüğünde ne yapmalısın?",
        "options": ["Beklemeliyim", "Hemen 112'yi aramalıyım", "Fotoğraf çekmeliyim"],
        "correct": 1,
        "category": "B",
        "explanation": "Tehlike gördüğünde hemen 112'yi ara - erken ihbar hayat kurtarır!"
    },
    {
        "question": "Yangın sırasında kaçış yönü nasıl belirlenir?",
        "options": ["Rastgele koşulur", "Rüzgârın tersine, dumandan uzağa", "Yangına doğru"],
        "correct": 1,
        "category": "B",
        "explanation": "Rüzgârın ters yönüne, dumandan uzağa kaçılmalıdır!"
    }
]

# ==================== EĞİTİCİ İÇERİK - BÖLÜM C: Orman Türleri ve İsimleri ====================
FOREST_TYPES_QUIZ = [
    {
        "question": "Türkiye'deki önemli orman türlerini tanıyor musun?",
        "options": ["Sadece çam var", "Kızılçam, Karaçam, Meşe, Sedir gibi çeşitler", "Orman türü yok"],
        "correct": 1,
        "category": "C",
        "explanation": "Türkiye'de Kızılçam, Karaçam, Meşe, Sedir, Kayın gibi birçok tür var!"
    },
    {
        "question": "Ormanlık alanlar iklim bölgelerine göre farklı mı?",
        "options": ["Hayır, hepsi aynı", "Evet, her bölgenin kendine özgü ormanları var", "Sadece renkleri farklı"],
        "correct": 1,
        "category": "C",
        "explanation": "Karadeniz nemli ormanları, Akdeniz kızılçamları, İç Anadolu step bitkileri..."
    },
    {
        "question": "Endemik tür ne demek?",
        "options": ["Her yerde bulunan", "Sadece belirli bir bölgede yaşayan", "Nesli tükenmiş"],
        "correct": 1,
        "category": "C",
        "explanation": "Endemik türler sadece belirli bir bölgede yaşar - Toros Sediri gibi!"
    },
    {
        "question": "Toros Sediri nerede yetişir?",
        "options": ["Karadeniz", "Akdeniz Bölgesi - Toroslar", "Marmara"],
        "correct": 1,
        "category": "C",
        "explanation": "Toros Sediri, Akdeniz Bölgesi'ndeki Toros Dağları'nda yetişen endemik türdür."
    },
    {
        "question": "Ormanların flora/fauna çeşitliliğine etkisi nedir?",
        "options": ["Etkisi yok", "Binlerce bitki ve hayvan türüne ev sahipliği yapar", "Sadece ağaçlar önemli"],
        "correct": 1,
        "category": "C",
        "explanation": "Ormanlar binlerce bitki, hayvan, mantar ve mikroorganizmaya ev sahipliği yapar!"
    }
]

# ==================== EĞİTİCİ İÇERİK - BÖLÜM D: Ekosistem ve Ormanın Önemi ====================
ECOSYSTEM_QUIZ = [
    {
        "question": "Ormanlar iklimi nasıl düzenler?",
        "options": ["Düzenlemez", "Oksijen üretir, karbondioksit emer, nem sağlar", "Sadece gölge yapar"],
        "correct": 1,
        "category": "D",
        "explanation": "Ormanlar oksijen üretir, CO2 emer, yağış döngüsünü düzenler!"
    },
    {
        "question": "Ormanlar hayvanlar için neden önemli?",
        "options": ["Önemli değil", "Doğal yaşam alanı ve besin kaynağı", "Sadece kuşlar için"],
        "correct": 1,
        "category": "D",
        "explanation": "Ormanlar binlerce hayvan türü için yuva, besin ve koruma sağlar!"
    },
    {
        "question": "Ormanlar toprak erozyonunu nasıl önler?",
        "options": ["Önlemez", "Kökleri toprağı tutar, yapraklar yağmuru yavaşlatır", "Sadece güzel görünür"],
        "correct": 1,
        "category": "D",
        "explanation": "Ağaç kökleri toprağı tutar, yapraklar yağmur etkisini azaltır!"
    },
    {
        "question": "Bir orman yok olursa ne olur?",
        "options": ["Hiçbir şey", "Hayvanlar yuvasız kalır, iklim bozulur, erozyon artar", "Daha çok yer olur"],
        "correct": 1,
        "category": "D",
        "explanation": "Orman kaybı: habitat kaybı, iklim değişikliği, erozyon, sel riski..."
    },
    {
        "question": "Ormanlar su döngüsünde nasıl rol oynar?",
        "options": ["Oynamaz", "Suyu emer, buharlaştırır, yağışa dönüştürür", "Sadece su içer"],
        "correct": 1,
        "category": "D",
        "explanation": "Ormanlar suyu emer, terleme ile buharlaştırır ve yağış döngüsünü destekler!"
    }
]

# Tüm eğitici quizleri birleştir
ALL_EDUCATIONAL_QUIZZES = {
    "A": FIRE_KNOWLEDGE_QUIZ,
    "B": BEHAVIOR_AWARENESS_QUIZ,
    "C": FOREST_TYPES_QUIZ,
    "D": ECOSYSTEM_QUIZ
}

# NPC Diyaloglari - Robot ECO-BOT
NPC_DIALOGUES = {
    1: [
        "*BIP BOP* Merhaba genc gonullu! Ben ECO-BOT, orman koruma robotuyum.",
        "Sensorlerim tehlikeli atiklar tespit etti! Cam siseler yangin riski olusturuyor.",
        "Analiz: Gunes isigi + cam = mercek etkisi = YANGIN TEHLIKESI!",
        "Gorev: Cam -> YESIL kutu | Sigara/Cop -> GRI kutu. Karistirma!",
        "Hayvan tarama aktif... Korkmus canlilar tespit edildi. E tusu ile kurtar!",
        "Su pompasi sistemi hazir. Sol tik ile yanginlari sondur. Basarilar, gonullu!"
    ],
    2: [
        "*BIP* Geyik Daglari bolgesine hos geldin! Sicaklik sensorleri alarm veriyor.",
        "Veri analizi: Yangin ucgeni = Isi + Oksijen + Yanici madde.",
        "Ruzgar hizi olcumu: YUKSEK! Alevler hizla yayilabilir.",
        "Uyari: Sigara izmaritleri %90 yangin sebebi! Hepsini topla.",
        "Yangin seridi nedir biliyor musun? Ogrenmeye hazir misin?",
        "Gorev: Tum atiklari dogru kutuya at, yangini sondur!"
    ],
    3: [
        "*UYARI* Olimpos-Beydaglari bolgesinde tehlike var!",
        "Turistik bolge - sigara izmaritleri ve cop tehlikesi!",
        "Hayvan GPS'i aktif. Panik halinde canlilar tespit edildi.",
        "Atik siniflandirma: CAM = geri donusum | SIGARA = cop kutusu",
        "Her atik dogru yere gitmeli!",
        "Bilgi bankasi guncelleniyor... Sorulara hazir ol!"
    ],
    4: [
        "*BIP BOP* Amanos Daglari - Ekosistem tarama modu aktif!",
        "Defne agaclari tespit edildi. Burasi baharat yolunun baslangici!",
        "Ekosistem analizi: Her canli birbirine bagli. Denge onemli!",
        "Elektrik hatlarina dikkat! Kivilcim tehlikesi var.",
        "Besin zinciri simulasyonu hazirlaniyor...",
        "Gorev: Tum hedefleri tamamla, ORMAN KAHRAMANI ol!"
    ],
    5: [
        "*BIP* Kazdaglari - Endemik tur bolgesi!",
        "Kazdagi Goknari SADECE burada yetisir! Korumamiz lazim.",
        "2019 yangini burada buyuk tahribat yapti.",
        "Bu senin final sinavin! Tum ogrendiklerini uygula!",
        "Atik + Yangin + Hayvan kurtarma gorevlerin var!",
        "Inaniyorum sana gonullu! Sen bir ORMAN KAHRAMANISIN! *BIP*"
    ]
}
