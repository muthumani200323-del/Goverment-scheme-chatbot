# 🏛️ GovScheme Chatbot
### Empowering Citizens Through Support on Government Schemes

---

## 📁 PROJECT STRUCTURE

```
govscheme_chatbot/
├── app.py                  ← Main Flask application
├── requirements.txt        ← Python packages list
├── database/
│   └── setup.sql           ← MySQL database & sample data
├── templates/
│   ├── base.html           ← Common layout (navbar, footer)
│   ├── index.html          ← Home page
│   ├── chat.html           ← Chatbot page
│   ├── schemes.html        ← All schemes listing
│   ├── scheme_detail.html  ← Individual scheme detail
│   ├── admin.html          ← Admin dashboard
│   └── admin_add.html      ← Add new scheme form
└── static/
    ├── css/
    │   ├── style.css       ← Main styles
    │   └── chat.css        ← Chat page styles
    └── js/
        ├── main.js         ← Navigation JS
        └── chat.js         ← Chatbot JS logic
```

---

## ⚙️ STEP-BY-STEP SETUP (இந்த படிகளை பின்பற்றுங்கள்)

### STEP 1 — Python Install பண்ணுங்கள்
```
Python 3.8 அல்லது அதிகமான version install ஆகியிருக்க வேண்டும்.
Download: https://www.python.org/downloads/
```

### STEP 2 — MySQL Install பண்ணுங்கள்
```
MySQL Community Server download பண்ணுங்கள்:
https://dev.mysql.com/downloads/mysql/

அல்லது XAMPP install பண்ணுங்கள் (easy option):
https://www.apachefriends.org/download.html
→ XAMPP install பண்ணி phpMyAdmin open பண்ணுங்கள்
```

### STEP 3 — Project Folder Extract பண்ணுங்கள்
```
1. govscheme_chatbot.rar extract பண்ணுங்கள்
2. Folder-ஐ எங்கு வேண்டுமானாலும் வையுங்கள் (e.g., Desktop)
```

### STEP 4 — Terminal / Command Prompt திறக்கவும்
```
Windows: Start → "cmd" தேடி திறக்கவும்
Mac/Linux: Terminal திறக்கவும்
```

### STEP 5 — Project Folder-க்கு செல்லுங்கள்
```bash
cd Desktop\govscheme_chatbot
# அல்லது உங்கள் path:
cd C:\Users\YourName\Desktop\govscheme_chatbot
```

### STEP 6 — Python Packages Install பண்ணுங்கள்
```bash
pip install -r requirements.txt
```
*இது Flask மற்றும் MySQL connector install பண்ணும்*

### STEP 7 — MySQL Database Setup பண்ணுங்கள்

**Option A - phpMyAdmin (Recommended for beginners):**
```
1. XAMPP திறந்து Apache + MySQL Start பண்ணுங்கள்
2. Browser-ல் http://localhost/phpmyadmin திறக்கவும்
3. "Import" tab-ல் click பண்ணுங்கள்
4. "Choose File" → database/setup.sql file select பண்ணுங்கள்
5. "Go" button click பண்ணுங்கள்
```

**Option B - Command Line:**
```bash
mysql -u root -p < database/setup.sql
# Password கேட்டால் உங்கள் MySQL password enter பண்ணுங்கள்
# XAMPP-ல் default password: (blank) - just press Enter
```

### STEP 8 — app.py-ல் Password மாற்றுங்கள்

`app.py` file திறந்து இந்த line கண்டுபிடியுங்கள்:
```python
password="",        # << உங்கள் MySQL password இங்கே போடுங்கள்
```
உங்கள் MySQL password-ஐ quotes-க்குள் போடுங்கள்.
XAMPP users-க்கு: password="" (blank வையுங்கள்)

### STEP 9 — Flask App Start பண்ணுங்கள்
```bash
python app.py
```

### STEP 10 — Browser-ல் திறக்கவும்
```
http://localhost:5000
```

---

## 🌐 PAGES (Pages list)

| URL | Description |
|-----|-------------|
| `http://localhost:5000/` | Home Page - திட்ட வகைகள், Hero section |
| `http://localhost:5000/chat` | Chatbot Page - AI chat interface |
| `http://localhost:5000/schemes` | All Schemes - Filter by category/type |
| `http://localhost:5000/scheme/<id>` | Scheme Detail - Full information |
| `http://localhost:5000/admin` | Admin Dashboard - Stats & logs |
| `http://localhost:5000/admin/add` | Add New Scheme - Form |

---

## 💬 HOW TO USE THE CHATBOT

Chat page-ல் இந்த மாதிரி கேளுங்கள்:

**Tamil:**
- விவசாயிகளுக்கு என்ன திட்டங்கள்?
- கல்வி உதவித்தொகை பற்றி சொல்லுங்கள்
- பெண்களுக்கான திட்டங்கள்
- வீட்டு கடன் மானியம்

**English:**
- What schemes are available for farmers?
- Tell me about education scholarship
- Health insurance scheme
- Housing loan subsidy

---

## 🛠️ TECHNOLOGIES USED

| Technology | Usage |
|-----------|-------|
| Python 3.x | Backend logic |
| Flask | Web framework |
| MySQL | Database |
| HTML5 | Structure |
| CSS3 | Styling (responsive) |
| JavaScript | Frontend interactivity |
| Font Awesome | Icons |
| Google Fonts | Typography |

---

## 📊 DATABASE TABLES

### schemes
- id, name, category, govt_type, description, eligibility, benefits, how_to_apply, documents, website, keywords, views, created_at

### chat_logs
- id, user_query, results_count, created_at

---

## 🚨 COMMON ERRORS & SOLUTIONS

**Error: "No module named flask"**
```bash
pip install flask
```

**Error: "Access denied for MySQL"**
```
app.py-ல் password சரியாக இருக்கிறதா சரிபாருங்கள்
```

**Error: "Unknown database govscheme_db"**
```
database/setup.sql சரியாக import ஆகவில்லை.
Step 7 மீண்டும் பண்ணுங்கள்
```

**Port already in use:**
```bash
python app.py --port 5001
# அல்லது browser-ல் http://localhost:5001
```

---

## 🔧 ADDING MORE SCHEMES (Admin Panel)

1. `http://localhost:5000/admin/add` திறக்கவும்
2. Form-ல் scheme விவரங்கள் நிரப்பவும்
3. "Save Scheme" click பண்ணவும்

---

*Project by: GovScheme Chatbot Team*
*Stack: Python + Flask + MySQL + HTML/CSS/JS*
