from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import mysql.connector
import re
import hashlib
from datetime import datetime
from functools import wraps
from functools import wraps
import os                        # ← இந்த line add பண்ணுங்க
from dotenv import load_dotenv   # ← இந்த line add பண்ணுங்க
load_dotenv()                    # ← இந்த line add பண்ணுங்க

app = Flask(__name__)
app.secret_key = 'govscheme_secret_key_2024'

# ─────────────────────────────────────────────
# ADMIN CREDENTIALS — Change these!
# ─────────────────────────────────────────────
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin@123"   # << Change this to your own password

# ─────────────────────────────────────────────
# DATABASE CONFIG
# ─────────────────────────────────────────────
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME"),
    "port": int(os.getenv("DB_PORT", 3306))
}

def get_db():
    return mysql.connector.connect(**DB_CONFIG)

# ─────────────────────────────────────────────
# LOGIN REQUIRED DECORATOR
# ─────────────────────────────────────────────
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('admin_logged_in'):
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated

# ─────────────────────────────────────────────
# AUTO CREATE TABLES + SEED DATA
# ─────────────────────────────────────────────
def init_db():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        cursor.execute("""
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
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chat_logs (
                id            INT AUTO_INCREMENT PRIMARY KEY,
                user_query    TEXT,
                results_count INT DEFAULT 0,
                created_at    DATETIME DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """)

        cursor.execute("SELECT COUNT(*) FROM schemes")
        count = cursor.fetchone()[0]

        if count == 0:
            schemes_data = [
                ("PM Kisan Samman Nidhi", "Agriculture", "Central",
                 "Financial assistance of Rs.6000 per year to small and marginal farmers in 3 installments of Rs.2000 each.",
                 "Small and marginal farmers who own cultivable land up to 2 hectares.",
                 "Rs.6000 per year directly credited to bank account in 3 installments.",
                 "Register on PM Kisan portal (pmkisan.gov.in) or visit nearest Common Service Centre (CSC).",
                 "Aadhaar Card, Bank Passbook, Land Documents (Patta)",
                 "https://pmkisan.gov.in",
                 "farmer agriculture kisan land patta cultivator pm vivasayi"),

                ("Pradhan Mantri Awas Yojana (PMAY)", "Housing", "Central",
                 "Government housing subsidy scheme to help economically weaker sections build or buy their own house.",
                 "EWS/LIG/MIG category families who do not own a pucca house anywhere in India.",
                 "Interest subsidy up to Rs.2.67 lakh on home loans. Direct benefit up to Rs.1.5 lakh.",
                 "Apply at your local municipality or panchayat office, or online at pmaymis.gov.in.",
                 "Aadhaar Card, Income Certificate, Bank Account, No-house-ownership proof",
                 "https://pmaymis.gov.in",
                 "house home pmay awas housing loan subsidy"),

                ("Ayushman Bharat - PM JAY", "Health", "Central",
                 "Health insurance scheme providing free medical coverage up to Rs.5 lakh per year for poor families.",
                 "Families listed in SECC 2011 data. BPL card holders are eligible.",
                 "Free medical treatment up to Rs.5 lakh per year at empanelled government and private hospitals.",
                 "Check eligibility at Ayushman Bharat portal. Obtain Golden Card from nearest CSC.",
                 "Aadhaar Card, Ration Card",
                 "https://pmjay.gov.in",
                 "health insurance medical hospital treatment ayushman arogyam"),

                ("PM Mudra Yojana", "Employment", "Central",
                 "Provides loans up to Rs.10 lakh to small business owners. Three categories: Shishu, Kishore, Tarun.",
                 "Indian citizens above 18 years who want to start or expand a small business.",
                 "Shishu: up to Rs.50,000 | Kishore: up to Rs.5 lakh | Tarun: up to Rs.10 lakh",
                 "Apply at nearest bank branch or Micro Finance Institution (MFI).",
                 "Aadhaar Card, PAN Card, Business Plan, Bank Statement",
                 "https://mudra.org.in",
                 "loan business startup mudra employment"),

                ("PM Fasal Bima Yojana", "Agriculture", "Central",
                 "Crop insurance scheme that compensates farmers for losses due to natural calamities, pests and diseases.",
                 "All farmers including sharecroppers and tenant farmers growing notified crops.",
                 "Financial compensation for crop damage. Covers pre-sowing to post-harvest losses.",
                 "Apply through your bank branch or Kiosk. Use the Fasal Bima mobile App.",
                 "Land Documents, Aadhaar Card, Bank Passbook, Seed Purchase Receipt",
                 "https://pmfby.gov.in",
                 "crop insurance fasal bima agriculture flood drought"),

                ("Sukanya Samriddhi Yojana", "Women & Child", "Central",
                 "Special government savings scheme for the future of girl children offering high interest rate.",
                 "Girl children below 10 years of age. Maximum 2 accounts per family.",
                 "8.2% interest per year. Account matures at 21 years. Income tax exemption under Section 80C.",
                 "Open account at any Post Office or authorized bank with minimum deposit of Rs.250.",
                 "Girl child Birth Certificate, Parent Aadhaar Card and PAN Card",
                 "https://www.nsiindia.gov.in",
                 "girl child savings sukanya women education marriage"),

                ("National Scholarship Portal", "Education", "Central",
                 "Central government scholarship schemes for SC/ST/OBC/Minority students from Pre-Matric to PhD level.",
                 "Students from Class 9 to PhD. Specific income limits apply based on category.",
                 "Pre-Matric and Post-Matric scholarships. Tuition fee and maintenance allowance provided.",
                 "Register and apply online at scholarships.gov.in",
                 "Aadhaar Card, Bank Account, Caste Certificate, Income Certificate, Mark Sheet",
                 "https://scholarships.gov.in",
                 "scholarship education student sc st obc minority"),

                ("Atal Pension Yojana", "Social Security", "Central",
                 "Pension scheme for unorganized sector workers. Monthly pension of Rs.1000 to Rs.5000 after age 60.",
                 "Indian citizens between 18 to 40 years with a bank account. Not already covered under EPF/NPS.",
                 "Monthly pension Rs.1000 to Rs.5000 after age 60. Spouse continues pension after death.",
                 "Apply at your bank branch under APY (Atal Pension Yojana) section.",
                 "Aadhaar Card, Bank Account Details, Mobile Number",
                 "https://npscra.nsdl.co.in",
                 "pension retirement atal old age security"),

                ("Kalaignar Magalir Urimai Thittam", "Women & Child", "State",
                 "Tamil Nadu scheme providing Rs.1000 per month financial assistance to women who are head of the family.",
                 "Women who are the head of the family residing in Tamil Nadu. No age restriction.",
                 "Rs.1000 per month directly credited to bank account. Total Rs.12,000 per year.",
                 "Apply at your local Municipality or Village Panchayat office.",
                 "Aadhaar Card, Ration Card, Bank Passbook, Family Card",
                 "https://murasoli.tn.gov.in",
                 "women magalir kalaignar 1000 monthly tamilnadu"),

                ("Chief Minister Breakfast Scheme", "Education", "State",
                 "Tamil Nadu government scheme providing free nutritious breakfast to government school students daily.",
                 "Students in Classes 1 to 5 in government and government-aided schools in Tamil Nadu.",
                 "Free healthy breakfast every school day. Improves nutrition and school attendance.",
                 "No separate application needed. School enrollment is sufficient.",
                 "School Admission Documents",
                 "https://tnschools.gov.in",
                 "school breakfast free food children education tamilnadu"),

                ("TN Chief Minister Health Insurance Scheme", "Health", "State",
                 "Free health insurance up to Rs.5 lakh per year for ration card holding families in Tamil Nadu.",
                 "All families holding a valid ration card in Tamil Nadu.",
                 "Free treatment up to Rs.5 lakh per year. Covers 1168+ diseases at empanelled hospitals.",
                 "Eligibility is automatic for ration card holders. Show ration card at empanelled hospital.",
                 "Ration Card, Aadhaar Card",
                 "https://cmchistn.com",
                 "health hospital free treatment insurance tn tamilnadu"),

                ("Free Laptop Scheme TN", "Education", "State",
                 "Tamil Nadu government scheme providing free laptops to Class 11, 12 and ITI students.",
                 "Students in Class 11, 12 and ITI in government schools and colleges in Tamil Nadu.",
                 "Free Laptop with connectivity package provided to every eligible student.",
                 "School/College prepares the beneficiary list. No separate application required.",
                 "Student Enrollment Certificate",
                 "https://tnschools.gov.in",
                 "laptop free computer student education tn tamilnadu"),

                ("PM Vishwakarma Yojana", "Employment", "Central",
                 "Provides loan, training and market support to traditional craftsmen and artisans across India.",
                 "18 categories of artisans including carpenters, potters, blacksmiths, tailors, weavers.",
                 "Loan up to Rs.3 lakh at concessional rate. Rs.500 daily training stipend. Digital payment bonus.",
                 "Apply on PM Vishwakarma official portal at pmvishwakarma.gov.in",
                 "Aadhaar Card, Bank Account, Proof of trade/craft",
                 "https://pmvishwakarma.gov.in",
                 "craft artisan skill vishwakarma carpenter potter weaver tailor"),

                ("Stand Up India", "Employment", "Central",
                 "Provides bank loans from Rs.10 lakh to Rs.1 crore for SC/ST and women entrepreneurs.",
                 "SC/ST individuals and women entrepreneurs starting a new Greenfield enterprise.",
                 "Bank loan from Rs.10 lakh to Rs.1 crore. 7-year repayment period with moratorium.",
                 "Apply online at standupmitra.in portal or visit any scheduled commercial bank branch.",
                 "Aadhaar Card, PAN Card, Caste Certificate, Business Project Report",
                 "https://standupmitra.in",
                 "business loan sc st women entrepreneur startup"),

                ("Jal Jeevan Mission", "Infrastructure", "Central",
                 "Mission to provide functional tap water connection to every rural household in India.",
                 "Rural households without a piped tap water connection.",
                 "Free tap water connection. 55 litres of potable water per person per day assured.",
                 "Apply at your Village Panchayat office or submit request on JJM portal.",
                 "Aadhaar Card, Proof of Residence",
                 "https://jaljeevanmission.gov.in",
                 "water pipe drinking village rural nal jal jeevan"),

                ("Innuyir Kappom Scheme", "Agriculture", "State",
                 "Tamil Nadu scheme providing financial compensation to farmers for crop losses due to natural disasters.",
                 "Farmers owning or cultivating agricultural land in Tamil Nadu.",
                 "Revenue-based compensation for crop damage due to floods, drought or cyclone.",
                 "Apply through your Village Administrative Officer (VAO) with damage report.",
                 "Land Documents, Crop Damage Photographs, Aadhaar Card",
                 "https://www.tn.gov.in",
                 "farmer crop damage flood drought relief tamilnadu agriculture"),

                ("BC Post-Matric Scholarship - Tamil Nadu", "Education", "State",
                 "Fee reimbursement scholarship for Backward Class (BC) students studying UG, PG, Diploma, ITI and PhD in Tamil Nadu government and aided institutions.",
                 "BC community students who are Tamil Nadu natives. Annual parental income must not exceed Rs.2.5 lakh. Must study in Govt or Govt-Aided institution.",
                 "Full tuition fee + special fees + examination fees reimbursed annually for entire UG/PG duration.",
                 "Apply through college scholarship coordinator or on scholarships.gov.in. BC Welfare Department processes the application.",
                 "Community Certificate, Income Certificate, Nativity Certificate, Aadhaar Card, Bank Passbook, Bonafide Certificate, Previous Marksheets",
                 "https://bcmbcmw.tn.gov.in",
                 "bc scholarship education student backward class fee reimbursement ug pg diploma iti tamilnadu padippu udhavithokai"),

                ("SC Post-Matric Scholarship - Tamil Nadu (Adi Dravidar Welfare)", "Education", "State",
                 "Full fee reimbursement for Scheduled Caste (SC) students in Tamil Nadu for UG, PG, Diploma, ITI and PhD. Handled by Adi Dravidar and Tribal Welfare Department.",
                 "SC/SCA caste students who are Tamil Nadu natives. Annual parental income not exceeding Rs.2.5 lakh. Government or Government-Aided institution.",
                 "Full tuition fee + special fees + exam fees reimbursed. Additional maintenance allowance for hostellers.",
                 "Apply through college welfare officer. Institution forwards to district Adi Dravidar Welfare office. Also available at scholarships.gov.in.",
                 "Community Certificate, Income Certificate, Nativity Certificate, Aadhaar Card, Bank Passbook, Bonafide Certificate, Marksheets, Passport Photo",
                 "https://adi.tn.gov.in",
                 "sc scholarship education student scheduled caste fee reimbursement ug pg tamilnadu adi dravidar padippu udhavithokai"),

                ("MBC / DNC Post-Matric Scholarship - Tamil Nadu", "Education", "State",
                 "Scholarship for Most Backward Classes (MBC) and Denotified Communities (DNC) students for higher education in Tamil Nadu. No income restriction for some DNC groups.",
                 "MBC or DNC caste students, Tamil Nadu native. Income up to Rs.2.5 lakh (no condition for some DNC sub-groups). Govt/Aided institution.",
                 "Full tuition fee + exam fee reimbursed. Maintenance allowance for hostellers. Renewed every year.",
                 "Apply via college or on scholarships.gov.in under Tamil Nadu MBC/DNC schemes.",
                 "Community Certificate, Income Certificate (if applicable), Nativity Certificate, Aadhaar Card, Bank Passbook, Bonafide Certificate, Marksheets",
                 "https://bcmbcmw.tn.gov.in",
                 "mbc dnc scholarship education student most backward class denotified fee tamilnadu padippu udhavithokai"),

                ("OBC Post-Matric Scholarship (Central Govt)", "Education", "Central",
                 "Central government scholarship for OBC students including BC students in Tamil Nadu pursuing post-matric courses. Managed by Ministry of Social Justice.",
                 "OBC/BC students with non-creamy layer certificate. Annual income up to Rs.1 lakh. Enrolled in recognized post-matric institution.",
                 "Tuition fee reimbursed. Maintenance allowance based on course type and residential status.",
                 "Apply on scholarships.gov.in under OBC Post-Matric Scholarship. Verify through institution.",
                 "OBC/BC Non-Creamy Layer Certificate, Income Certificate, Aadhaar Card, Bank Passbook, Bonafide Certificate, Marksheets",
                 "https://scholarships.gov.in",
                 "obc bc scholarship education student backward class central government padippu udhavithokai"),

                ("Indira Gandhi Scholarship for Single Girl Child", "Education", "Central",
                 "UGC scholarship for single girl child pursuing PG courses. Covers all communities. Encourages higher education for single daughters.",
                 "Girl student who is the only child of her parents. Pursuing PG course in any recognized university or college. Any community.",
                 "Rs.3,100 per month for 2 years of PG course duration.",
                 "Apply through UGC portal or college. Submit affidavit from parents stating she is the only child.",
                 "Affidavit of being single girl child, PG Admission Proof, Aadhaar Card, Bank Passbook, Income Certificate, Marksheets",
                 "https://scholarships.gov.in",
                 "girl scholarship single child ug pg women education indira gandhi"),

                ("AICTE Pragati Scholarship for Girl Students", "Education", "Central",
                 "AICTE scholarship for girl students in AICTE-approved technical courses like Engineering, Pharmacy, MBA. One of the best-funded girl scholarships.",
                 "Girl students in first year or second year lateral entry of AICTE-approved courses. Family income up to Rs.8 lakh/year.",
                 "Rs.50,000 per year — tuition fee covered or Rs.30,000 whichever is less, plus Rs.20,000 contingency allowance.",
                 "Apply on aicte-india.org under Pragati Scholarship. Fill online form within deadline.",
                 "Aadhaar Card, Income Certificate, Admission Proof, Marksheets, Bank Passbook, Passport Photo",
                 "https://www.aicte-india.org/bureaus/development/pragati",
                 "girl scholarship aicte engineering pharmacy mba technical education pragati"),

                ("SC/ST Merit Scholarship - Tamil Nadu Higher Education", "Education", "State",
                 "Merit-based scholarship for SC/ST students who score high marks and join professional courses like Engineering, Medicine, Law in Tamil Nadu.",
                 "SC/ST students in Tamil Nadu. Must have scored minimum 60% in 12th. Joining professional UG course in Tamil Nadu.",
                 "Rs.3,000 to Rs.5,000 per year depending on course. Renewable based on academic performance.",
                 "Apply through Higher Education Department via college. Some institutions process automatically.",
                 "12th Marksheet, Community Certificate, Admission Proof, Nativity Certificate, Aadhaar Card, Bank Passbook",
                 "https://www.tn.gov.in/higherednew",
                 "sc st merit scholarship higher education professional engineering medicine tamilnadu"),

                ("Post-Matric Scholarship for Minorities", "Education", "Central",
                 "Central government scholarship for minority community students (Muslim, Christian, Sikh, Buddhist, Jain, Zoroastrian) from class 11 to PhD.",
                 "Minority community students. Annual family income up to Rs.2 lakh. Class 11 to PhD level.",
                 "Tuition fee, maintenance allowance, books and stationery allowance provided.",
                 "Apply on scholarships.gov.in under Minority Scholarship schemes.",
                 "Minority Community Certificate, Income Certificate, Aadhaar Card, Bank Passbook, Bonafide Certificate, Marksheets",
                 "https://scholarships.gov.in",
                 "minority scholarship muslim christian education student ug pg padippu"),

                ("Tamil Nadu Dr. Ambedkar Law University Scholarship", "Education", "State",
                 "Scholarship for SC/BC/MBC students studying Law courses in Tamil Nadu Dr. Ambedkar Law University and affiliated colleges.",
                 "SC/BC/MBC students studying LLB or LLM. Tamil Nadu native. Income up to Rs.2.5 lakh.",
                 "Tuition fee reimbursement. Exam fee covered. Annual renewal based on attendance and performance.",
                 "Apply through law college scholarship coordinator. Forwarded to university welfare department.",
                 "Community Certificate, Income Certificate, Aadhaar Card, Bank Passbook, Bonafide Certificate, Marksheets",
                 "https://www.tndalu.ac.in",
                 "law scholarship llb llm sc bc mbc tamilnadu ambedkar education student"),

                ("Chief Minister Special Scholarship for First Generation Learners", "Education", "State",
                 "Tamil Nadu scholarship for students who are the first in their family to pursue higher education. Encourages first-generation college students.",
                 "BC/MBC/SC/ST students who are the first in their family to attend college. Tamil Nadu native. Annual income up to Rs.2 lakh.",
                 "Rs.5,000 one-time grant. Additional book allowance. Fee concession in government colleges.",
                 "Apply through college admissions office. Submit declaration that no family member has attended college before.",
                 "Community Certificate, Income Certificate, Declaration Letter, Aadhaar Card, Bank Passbook, Bonafide Certificate",
                 "https://bcmbcmw.tn.gov.in",
                 "first generation college scholarship sc bc mbc tamilnadu education student higher"),

                ("Free Education for Girl Students - TN Government Colleges", "Education", "State",
                 "Tamil Nadu government policy providing completely free education — zero tuition fee — for all girl students in government arts and science colleges.",
                 "Girl students admitted to Tamil Nadu Government Arts and Science Colleges. Any community.",
                 "100% tuition fee waiver. No separate application needed — benefit is automatic on admission.",
                 "Automatic on admission to government college. No application required.",
                 "College Admission Documents, Aadhaar Card",
                 "https://www.tn.gov.in/higherednew",
                 "girl free education tamilnadu government college fee waiver women scholarship"),

                ("NMMS - National Means-cum-Merit Scholarship", "Education", "Central",
                 "Central scholarship for meritorious students from economically weaker sections studying in Class 9 to 12 in government schools.",
                 "Students in Class 8 who clear NMMS exam. Annual parental income up to Rs.3.5 lakh. Studying in government or government-aided school.",
                 "Rs.12,000 per year (Rs.1,000 per month) from Class 9 to Class 12.",
                 "Apply through state education department. Appear for NMMS state-level examination. Shortlisted candidates get scholarship.",
                 "NMMS Exam Hall Ticket, 8th Marksheet, Income Certificate, Aadhaar Card, Bank Passbook",
                 "https://scholarships.gov.in",
                 "nmms school scholarship class 9 10 11 12 merit means education government student"),

                ("BC Free Coaching Scheme for Competitive Exams", "Education", "State",
                 "Tamil Nadu scheme providing free coaching classes to BC students preparing for TNPSC, SSC, Banking, Railway and other government competitive examinations.",
                 "BC community students who are Tamil Nadu natives. Should have UG degree or be in final year. Age up to 30 years.",
                 "Free coaching classes, study materials, and practice tests for competitive exams.",
                 "Apply at nearest BC Welfare District Office or online at bcmbcmw.tn.gov.in.",
                 "Community Certificate, Educational Qualification Certificate, Aadhaar Card, Passport Photo",
                 "https://bcmbcmw.tn.gov.in",
                 "bc free coaching competitive exam tnpsc ssc bank railway education tamilnadu"),
            ]
            insert_sql = """INSERT INTO schemes (name,category,govt_type,description,eligibility,
                            benefits,how_to_apply,documents,website,keywords)
                            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
            cursor.executemany(insert_sql, schemes_data)
            conn.commit()
            print(f"✅ {len(schemes_data)} schemes inserted!")

        cursor.close()
        conn.close()
        print("✅ Database ready!")
    except Exception as e:
        print(f"❌ DB Init Error: {e}")

# ─────────────────────────────────────────────
# CHATBOT LOGIC
# ─────────────────────────────────────────────
SYNONYM_MAP = {
    'padippu': 'education',
    'படிப்பு': 'education',
    'scholarship': 'scholarship education student',
    'udhavithokai': 'scholarship',
    'உதவித்தொகை': 'scholarship',
    'sc': 'sc scholarship education',
    'bc': 'bc scholarship education',
    'mbc': 'mbc scholarship education',
    'dnc': 'dnc scholarship',
    'student': 'education scholarship student',
    'college': 'education college student',
    'school': 'education school student',
    'fees': 'education fees scholarship',
    'fee': 'education fees scholarship',
    'vivasayi': 'agriculture farmer',
    'kitsan': 'agriculture farmer kisan',
    'veedu': 'housing home',
    'hospital': 'health medical',
    'maruthuvam': 'health medical hospital',
    'thozhil': 'employment business',
    'katam': 'loan business',
    'penn': 'women magalir',
    'penmani': 'women magalir',
}

def find_schemes(user_input):
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        raw_words = re.findall(r'\w+', user_input.lower())
        stop_words = {'what','is','are','the','a','an','about','tell','me',
                      'government','for','how','can','get','apply',
                      'info','information','please','help','show','give','list',
                      'and','or','in','on','of','to','at','by','do','does','any'}
        expanded = []
        for w in raw_words:
            if w in stop_words:
                continue
            expanded.append(w)
            if w in SYNONYM_MAP:
                expanded.extend(SYNONYM_MAP[w].split())
        keywords = list(dict.fromkeys(expanded))
        if not keywords:
            cursor.execute("SELECT * FROM schemes ORDER BY views DESC LIMIT 5")
            results = cursor.fetchall()
            cursor.close(); db.close()
            return results, "popular"
        conditions = []
        params = []
        for kw in keywords[:8]:
            conditions.append("(name LIKE %s OR description LIKE %s OR category LIKE %s OR eligibility LIKE %s OR keywords LIKE %s OR benefits LIKE %s)")
            like = f'%{kw}%'
            params.extend([like, like, like, like, like, like])
        query = f"SELECT * FROM schemes WHERE {' OR '.join(conditions)} ORDER BY views DESC LIMIT 10"
        cursor.execute(query, params)
        results = cursor.fetchall()
        for r in results:
            cursor.execute("UPDATE schemes SET views = views + 1 WHERE id = %s", (r['id'],))
        db.commit()
        cursor.close(); db.close()
        return results, "search"
    except Exception as e:
        print(f"find_schemes error: {e}")
        return [], "error"

def generate_response(user_input, schemes, search_type):
    greetings = ['hi','hello','hey','vanakkam','hai','good morning','good afternoon']
    if any(g in user_input.lower() for g in greetings):
        return {"type":"greeting",
                "message":"Hello! 👋 I am your Government Schemes Assistant. Ask me about Education, Agriculture, Health, Housing, Employment and more!",
                "schemes":[]}
    if not schemes:
        return {"type":"not_found",
                "message":"Sorry, no matching schemes found. Try keywords like: education, farmer, health, housing, women, employment, pension, loan.",
                "schemes":[]}
    prefix = "Popular Government Schemes:" if search_type=="popular" else f"Schemes related to '{user_input}':"
    return {"type":"results","message":f"✅ {prefix}","schemes":schemes}

# ─────────────────────────────────────────────
# PUBLIC ROUTES
# ─────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat')
def chat():
    return render_template('chat.html')

@app.route('/schemes')
def schemes_page():
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        category = request.args.get('category','all')
        govt_type = request.args.get('type','all')
        query = "SELECT * FROM schemes WHERE 1=1"
        params = []
        if category != 'all':
            query += " AND category = %s"; params.append(category)
        if govt_type != 'all':
            query += " AND govt_type = %s"; params.append(govt_type)
        query += " ORDER BY name"
        cursor.execute(query, params)
        schemes = cursor.fetchall()
        cursor.execute("SELECT DISTINCT category FROM schemes ORDER BY category")
        categories = [r['category'] for r in cursor.fetchall()]
        cursor.close(); db.close()
        return render_template('schemes.html', schemes=schemes, categories=categories,
                               selected_cat=category, selected_type=govt_type)
    except Exception as e:
        return f"<h2>Error</h2><p>{e}</p>", 500

@app.route('/scheme/<int:scheme_id>')
def scheme_detail(scheme_id):
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM schemes WHERE id = %s", (scheme_id,))
        scheme = cursor.fetchone()
        cursor.close(); db.close()
        if not scheme:
            return redirect(url_for('schemes_page'))
        return render_template('scheme_detail.html', scheme=scheme)
    except Exception as e:
        return f"<h2>Error</h2><p>{e}</p>", 500

@app.route('/api/chat', methods=['POST'])
def api_chat():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error":"Invalid request"}), 400
        user_input = data.get('message','').strip()
        if not user_input:
            return jsonify({"error":"Empty message"}), 400
        schemes, search_type = find_schemes(user_input)
        response = generate_response(user_input, schemes, search_type)
        try:
            db = get_db()
            cursor = db.cursor()
            cursor.execute("INSERT INTO chat_logs (user_query, results_count, created_at) VALUES (%s,%s,NOW())",
                           (user_input, len(schemes)))
            db.commit(); cursor.close(); db.close()
        except: pass
        return jsonify(response)
    except Exception as e:
        return jsonify({"type":"error","message":"Server error. Please try again.","schemes":[]}), 500

# ─────────────────────────────────────────────
# ADMIN LOGIN / LOGOUT
# ─────────────────────────────────────────────
@app.route('/admin/login', methods=['GET','POST'])
def admin_login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username','').strip()
        password = request.form.get('password','').strip()
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['admin_logged_in'] = True
            session['admin_user'] = username
            return redirect(url_for('admin'))
        else:
            error = "Invalid username or password. Please try again."
    return render_template('admin_login.html', error=error)

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    session.pop('admin_user', None)
    return redirect(url_for('admin_login'))

# ─────────────────────────────────────────────
# PROTECTED ADMIN ROUTES
# ─────────────────────────────────────────────
@app.route('/admin')
@login_required
def admin():
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT COUNT(*) as total FROM schemes"); total = cursor.fetchone()['total']
        cursor.execute("SELECT COUNT(*) as total FROM chat_logs"); chats = cursor.fetchone()['total']
        cursor.execute("SELECT * FROM chat_logs ORDER BY created_at DESC LIMIT 10"); logs = cursor.fetchall()
        cursor.execute("SELECT * FROM schemes ORDER BY views DESC LIMIT 5"); popular = cursor.fetchall()
        cursor.close(); db.close()
        return render_template('admin.html', total_schemes=total, total_chats=chats,
                               logs=logs, popular=popular)
    except Exception as e:
        return f"<h2>Error</h2><p>{e}</p>", 500

@app.route('/admin/add', methods=['GET','POST'])
@login_required
def admin_add():
    if request.method == 'POST':
        try:
            db = get_db()
            cursor = db.cursor()
            cursor.execute("""INSERT INTO schemes (name,category,govt_type,description,eligibility,
                              benefits,how_to_apply,documents,website,keywords) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                (request.form['name'], request.form['category'], request.form['govt_type'],
                 request.form['description'], request.form['eligibility'], request.form['benefits'],
                 request.form['how_to_apply'], request.form['documents'], request.form['website'],
                 request.form['keywords']))
            db.commit(); cursor.close(); db.close()
            return redirect(url_for('admin'))
        except Exception as e:
            return f"<h2>Error</h2><p>{e}</p>", 500
    return render_template('admin_add.html')

@app.route('/admin/delete/<int:scheme_id>', methods=['POST'])
@login_required
def admin_delete(scheme_id):
    try:
        db = get_db()
        cursor = db.cursor()
        cursor.execute("DELETE FROM schemes WHERE id = %s", (scheme_id,))
        db.commit(); cursor.close(); db.close()
        return redirect(url_for('admin'))
    except Exception as e:
        return f"<h2>Error</h2><p>{e}</p>", 500

if __name__ == '__main__':
    print("Starting GovScheme Chatbot...")
    print("Initializing database...")
    init_db()
    print("Server running at http://localhost:5000")
    print(f"Admin login: username='{ADMIN_USERNAME}' password='{ADMIN_PASSWORD}'")
app.run(debug=False)