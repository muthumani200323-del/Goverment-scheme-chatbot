 ============================================================
-- GOVERNMENT SCHEMES CHATBOT - DATABASE SETUP
-- Run this file first before starting the Flask app
-- ============================================================

CREATE DATABASE IF NOT EXISTS govscheme_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE govscheme_db;

-- ─────────────────────────────────
-- SCHEMES TABLE
-- ─────────────────────────────────
CREATE TABLE IF NOT EXISTS schemes (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    name        VARCHAR(300) NOT NULL,
    category    VARCHAR(100) NOT NULL,
    govt_type   ENUM('Central','State','Both') DEFAULT 'Central',
    description TEXT,
    eligibility TEXT,
    benefits    TEXT,
    how_to_apply TEXT,
    documents   TEXT,
    website     VARCHAR(500),
    keywords    VARCHAR(500),
    views       INT DEFAULT 0,
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ─────────────────────────────────
-- CHAT LOGS TABLE
-- ─────────────────────────────────
CREATE TABLE IF NOT EXISTS chat_logs (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    user_query    TEXT,
    results_count INT DEFAULT 0,
    created_at    DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ─────────────────────────────────
-- SAMPLE DATA – CENTRAL GOVT SCHEMES
-- ─────────────────────────────────
INSERT INTO schemes (name, category, govt_type, description, eligibility, benefits, how_to_apply, documents, website, keywords) VALUES

('PM Kisan Samman Nidhi', 'Agriculture', 'Central',
 'விவசாயிகளுக்கு ஆண்டுக்கு ₹6000 நிதி உதவி வழங்கும் திட்டம். 3 தவணைகளாக ₹2000 வீதம் வழங்கப்படும்.',
 'சொந்த நிலம் வைத்திருக்கும் சிறு மற்றும் குறு விவசாயிகள். 2 ஹெக்டேர் வரை நிலம் இருக்க வேண்டும்.',
 'ஆண்டுக்கு ₹6000 நேரடியாக வங்கி கணக்கில் வரவு வைக்கப்படும்.',
 'PM Kisan இணையதளத்தில் பதிவு செய்யவும் அல்லது Common Service Centre (CSC) மூலம் விண்ணப்பிக்கவும்.',
 'ஆதார் கார்டு, வங்கி பாஸ்புக், நில ஆவணங்கள்',
 'https://pmkisan.gov.in',
 'farmer agriculture kisan vivasayi land patta cultivator pm'),

('Pradhan Mantri Awas Yojana (PMAY)', 'Housing', 'Central',
 'பொருளாதாரத்தில் பின்தங்கிய மக்களுக்கு வீடு கட்ட அரசு மானியம் வழங்கும் திட்டம்.',
 'EWS/LIG/MIG குழுக்களைச் சேர்ந்தவர்கள். சொந்தமாக வீடு இல்லாதவர்கள்.',
 '₹2.67 லட்சம் வரை வீட்டு கடன் வட்டி மானியம். ₹1.5 லட்சம் வரை நேரடி மானியம்.',
 'உங்கள் நகராட்சி அல்லது பஞ்சாயத்து அலுவலகத்தில் விண்ணப்பிக்கவும். PMAY இணையதளத்தில் ஆன்லைனிலும் விண்ணப்பிக்கலாம்.',
 'ஆதார், வருமான சான்றிதழ், வங்கி கணக்கு, வீட்டு நிலை சான்று',
 'https://pmaymis.gov.in',
 'house home veedu pmay awas housing loan subsidy'),

('Ayushman Bharat - PM JAY', 'Health', 'Central',
 'ஏழை மற்றும் பாதிக்கப்பட்ட குடும்பங்களுக்கு ஆண்டுக்கு ₹5 லட்சம் வரை இலவச சிகிச்சை.',
 'SECC 2011 தரவில் உள்ள குடும்பங்கள். BPL குடும்பங்கள் தகுதியானவர்கள்.',
 'ஆண்டுக்கு ₹5 லட்சம் வரை இலவச மருத்துவ சிகிச்சை. அரசு மற்றும் தனியார் ஆஸ்பத்திரிகளில் இலவச அனுமதி.',
 'Ayushman Bharat இணையதளத்தில் தகுதி சரிபார்க்கவும். Golden Card பெறவும்.',
 'ஆதார் கார்டு, ரேஷன் கார்டு',
 'https://pmjay.gov.in',
 'health insurance medical hospital treatment ayushman arogyam'),

('PM Mudra Yojana', 'Employment', 'Central',
 'சிறு தொழில் தொடங்க ₹10 லட்சம் வரை கடன் வழங்கும் திட்டம். Shishu, Kishore, Tarun என மூன்று வகைகள்.',
 '18 வயது மேல் உள்ள இந்திய குடிமக்கள். சிறு தொழில் தொடங்க விரும்புபவர்கள்.',
 'Shishu: ₹50,000 வரை. Kishore: ₹5 லட்சம் வரை. Tarun: ₹10 லட்சம் வரை கடன்.',
 'அருகிலுள்ள வங்கி அல்லது MFI மூலம் விண்ணப்பிக்கவும்.',
 'ஆதார், PAN கார்டு, தொழில் திட்ட அறிக்கை, வங்கி statement',
 'https://mudra.org.in',
 'loan business startup mudra employment thozhil katam'),

('PM Fasal Bima Yojana', 'Agriculture', 'Central',
 'விவசாயிகளின் பயிர்களுக்கு இயற்கை சேதம் ஏற்படும்போது காப்பீடு வழங்கும் திட்டம்.',
 'அனைத்து விவசாயிகளும். கடன் பெற்ற விவசாயிகளுக்கு கட்டாயம்.',
 'பயிர் சேதத்திற்கு நியாயமான இழப்பீடு. கோரிக்கை மறுக்கப்பட்டால் மேல்முறையீடு வசதி.',
 'உங்கள் வங்கி அல்லது கியோஸ்க் மூலம் விண்ணப்பிக்கவும். Fasal Bima ஆப் பயன்படுத்தவும்.',
 'நில ஆவணங்கள், ஆதார், வங்கி பாஸ்புக், விதை கொள்முதல் ரசீது',
 'https://pmfby.gov.in',
 'crop insurance fasal bima agriculture flood drought'),

('Sukanya Samriddhi Yojana', 'Women & Child', 'Central',
 'பெண் குழந்தைகளின் எதிர்காலத்திற்காக சிறப்பு சேமிப்பு திட்டம். அதிக வட்டி விகிதம்.',
 '10 வயதுக்கு கீழ் உள்ள பெண் குழந்தைகள். ஒரு குடும்பத்திற்கு அதிகபட்சம் 2 கணக்கு.',
 'ஆண்டுக்கு 8.2% வட்டி. 21 வயதில் முதிர்வு. வருமான வரி விலக்கு.',
 'தபால் அலுவலகம் அல்லது வங்கியில் ₹250 குறைந்தபட்ச தொகையுடன் கணக்கு திறக்கலாம்.',
 'பெண் குழந்தையின் பிறப்பு சான்றிதழ், பெற்றோர் ஆதார் மற்றும் PAN',
 'https://www.nsiindia.gov.in',
 'girl child savings sukanya women education marriage'),

('National Scholarship Portal', 'Education', 'Central',
 'SC/ST/OBC/Minority மாணவர்களுக்கு மத்திய அரசு வழங்கும் பல்வேறு உதவித்தொகை திட்டங்கள்.',
 '9ம் வகுப்பு முதல் PhD வரை உள்ள மாணவர்கள். குறிப்பிட்ட வருமான வரம்பு உள்ளவர்கள்.',
 'Pre-Matric, Post-Matric உதவித்தொகை. Tuition fee, maintenance allowance வழங்கப்படும்.',
 'scholarships.gov.in இணையதளத்தில் பதிவு செய்து விண்ணப்பிக்கவும்.',
 'ஆதார், வங்கி கணக்கு, சாதி சான்றிதழ், வருமான சான்றிதழ், மதிப்பெண் பட்டியல்',
 'https://scholarships.gov.in',
 'scholarship education student sc st obc minority padippu'),

('Atal Pension Yojana', 'Social Security', 'Central',
 'அசங்கடிய தொழிலாளர்களுக்கு ஓய்வூதிய திட்டம். ₹1000 முதல் ₹5000 வரை மாத ஓய்வூதியம்.',
 '18-40 வயது இந்திய குடிமக்கள். வங்கி கணக்கு வைத்திருக்க வேண்டும். EPF/NPS இல் இல்லாதவர்கள்.',
 '₹1000 - ₹5000 மாத ஓய்வூதியம் 60 வயதிற்கு பிறகு. மரணம் ஏற்பட்டால் துணைவிக்கு தொடரும்.',
 'உங்கள் வங்கி கிளையில் விண்ணப்பிக்கவும். APY பிரிவில் பதிவு செய்யவும்.',
 'ஆதார், வங்கி கணக்கு விவரங்கள்',
 'https://npscra.nsdl.co.in',
 'pension retirement atal old age security'),

-- ─────────────────────────────────
-- TAMIL NADU STATE SCHEMES
-- ─────────────────────────────────
('Kalaignar Magalir Urimai Thittam', 'Women & Child', 'State',
 'தமிழ்நாட்டில் குடும்பத்தலைவியாக உள்ள பெண்களுக்கு மாதம் ₹1000 நிதி உதவி.',
 'தமிழ்நாட்டில் வசிக்கும் குடும்பத்தலைவியான பெண்கள். வயது வரம்பு இல்லை.',
 'மாதம் ₹1000 நேரடியாக வங்கி கணக்கில் வரவு. ஆண்டுக்கு ₹12,000.',
 'உங்கள் நகராட்சி / கிராம பஞ்சாயத்தில் விண்ணப்பிக்கவும். முக்கிய செயலாளர் அலுவலகத்திலும் விண்ணப்பிக்கலாம்.',
 'ஆதார் கார்டு, ரேஷன் கார்டு, வங்கி பாஸ்புக், குடும்ப அட்டை',
 'https://murasoli.tn.gov.in',
 'women magalir kalaignar 1000 monthly payout tamilnadu'),

('Chief Minister Breakfast Scheme', 'Education', 'State',
 'தமிழ்நாட்டில் அரசு பள்ளி மாணவர்களுக்கு இலவச காலை உணவு வழங்கும் திட்டம்.',
 'அரசு மற்றும் அரசு உதவி பெறும் பள்ளிகளில் 1-5 வகுப்பு படிக்கும் மாணவர்கள்.',
 'தினமும் இலவச காலை சாப்பாடு. சத்துணவு நலன் உறுதி செய்யப்படுகிறது.',
 'பள்ளியில் சேர்வதே போதுமானது. தனி விண்ணப்பம் தேவையில்லை.',
 'பள்ளி சேர்க்கை ஆவணங்கள்',
 'https://tnschools.gov.in',
 'school breakfast free food children education tamilnadu'),

('Tamil Nadu Chief Minister Health Insurance Scheme', 'Health', 'State',
 'தமிழ்நாட்டில் கட்டற்ற, பொருளாதாரத்தில் பின்தங்கிய குடும்பங்களுக்கு இலவச மருத்துவ காப்பீடு.',
 'ரேஷன் கார்டு வைத்திருக்கும் தமிழ்நாட்டு குடும்பங்கள்.',
 'ஆண்டுக்கு ₹5 லட்சம் வரை இலவச சிகிச்சை. 1168+ நோய்களுக்கு சிகிச்சை.',
 'உங்கள் ரேஷன் கார்டு இருந்தால் தானாக தகுதி கிடைக்கும். ஆஸ்பத்திரியில் காட்டினால் போதும்.',
 'ரேஷன் கார்டு, ஆதார் கார்டு',
 'https://cmchistn.com',
 'health hospital free treatment insurance tn tamilnadu'),

('Innuyir Kappom Scheme', 'Agriculture', 'State',
 'தமிழ்நாட்டு விவசாயிகளுக்கு இயற்கை சேதத்தில் இழப்பீடு வழங்கும் திட்டம்.',
 'தமிழ்நாட்டில் நிலம் வைத்திருக்கும் விவசாயிகள்.',
 'பயிர் சேதத்திற்கு வருவாய் அடிப்படையில் இழப்பீடு. ஹெக்டேருக்கு குறிப்பிட்ட தொகை வழங்கப்படும்.',
 'வருவாய் ஆய்வாளர் (VAO) மூலம் விண்ணப்பிக்கவும்.',
 'நில ஆவணங்கள், பயிர் சேத புகைப்படம், ஆதார்',
 'https://www.tn.gov.in',
 'farmer crop damage flood drought relief tamilnadu agriculture'),

('Free Laptop Scheme TN', 'Education', 'State',
 '11-12 வகுப்பு மற்றும் ITI மாணவர்களுக்கு இலவச மடிக்கணினி வழங்கும் திட்டம்.',
 'தமிழ்நாட்டு அரசு பள்ளிகள் மற்றும் அரசு கல்லூரிகளில் படிக்கும் மாணவர்கள்.',
 'இலவசமாக Laptop வழங்கப்படும். Connectivity package சேர்க்கப்படும்.',
 'பள்ளி / கல்லூரி மூலம் பட்டியல் தயாரிக்கப்படும். தனி விண்ணப்பம் தேவையில்லை.',
 'மாணவர் சேர்க்கை சான்றிதழ்',
 'https://tnschools.gov.in',
 'laptop free computer student education tn tamilnadu school college'),

('PM Vishwakarma Yojana', 'Employment', 'Central',
 'கைவினைஞர்கள் மற்றும் கட்டட தொழிலாளர்களுக்கு கடன், பயிற்சி மற்றும் சந்தை வசதி.',
 'தச்சர், குயவர், கொல்லர், தையல்காரர் உட்பட 18 வகை கைவினைஞர்கள்.',
 '₹3 லட்சம் வரை கடன், ₹500 தினசரி பயிற்சி படிப்பீடு, Digital payment bonus.',
 'PM Vishwakarma போர்டல் மூலம் விண்ணப்பிக்கவும்.',
 'ஆதார், வங்கி கணக்கு, தொழில் சான்று',
 'https://pmvishwakarma.gov.in',
 'craft artisan skill vishwakarma carpenter potter weaver'),

('Stand Up India', 'Employment', 'Central',
 'SC/ST மற்றும் பெண் தொழில்முனைவோருக்கு ₹10 லட்சம் முதல் ₹1 கோடி வரை வங்கி கடன்.',
 'SC/ST மற்றும் பெண்கள். புதிய Greenfield enterprise தொடங்குபவர்கள்.',
 '₹10 லட்சம் முதல் ₹1 கோடி வரை வங்கி கடன். 7 வருட திருப்பிக் கட்டல் வசதி.',
 'standupmitra.in போர்டலில் விண்ணப்பிக்கவும்.',
 'ஆதார், PAN, சாதி சான்றிதழ், தொழில் திட்ட அறிக்கை',
 'https://standupmitra.in',
 'business loan sc st women entrepreneur startup'),

('Nal Jal Scheme (JJM)', 'Infrastructure', 'Central',
 'ஒவ்வொரு கிராம வீட்டிலும் குழாய் நீர் இணைப்பு வழங்கும் Jal Jeevan Mission.',
 'குழாய் நீர் இணைப்பு இல்லாத கிராமப்புற குடும்பங்கள்.',
 'இலவச குழாய் நீர் இணைப்பு. ஆண்டுக்கு 55 லிட்டர் தரமான நீர் உறுதி.',
 'உங்கள் கிராம பஞ்சாயத்தில் விண்ணப்பிக்கவும். JJM போர்டலிலும் கோரிக்கை தாக்கல் செய்யலாம்.',
 'ஆதார் கார்டு, குடியிருப்பு சான்று',
 'https://jaljeevanmission.gov.in',
 'water pipe drinking village rural nal jal jeevan');

-- ─────────────────────────────────
-- VERIFY
-- ─────────────────────────────────
SELECT COUNT(*) AS total_schemes FROM schemes;
SELECT 'Database setup complete!' AS status;
