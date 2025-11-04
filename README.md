# 🌟 AI-Powered Credit Scoring System

### 🧠 Intelligent Credit Analysis & Visualization using Flask, Chart.js, and SQLite

![Dashboard Preview](https://github.com/DHARUN-1705/CREDIT-SCORING-SYSTEM/blob/main/preview.png?raw=true)

---

## 📘 Overview

**AI-Powered Credit Scoring System** is a smart, web-based dashboard that evaluates an applicant’s **creditworthiness** using AI-inspired logic.  
It considers income, debt, credit history, and age to generate an overall credit score with visual analytics.

This project provides:
- An intuitive **dashboard** with analytics and risk gauges.
- An **AI-based scoring system** that classifies applicants into Excellent, Good, Average, or Poor categories.
- **Data visualization** using Chart.js.
- **Real-time updates**, CSV exports, and database synchronization.

---

## 🚀 Features

✅ **AI-Based Scoring Algorithm**  
- Calculates credit score based on income, debt, credit history, and age.  
- Categorizes users as Excellent, Good, Average, or Poor.  

✅ **Interactive Dashboard**  
- Displays real-time applicant data in a stylish dark UI.  
- Integrated bar + line charts for visual comparison.  
- Risk Meter (doughnut gauge) for overall system risk.  

✅ **Full CRUD Functionality**  
- Add new applicants through the input form.  
- Delete existing applicants instantly (live update).  

✅ **Database + CSV Sync**  
- Data is stored in SQLite (`credit_data.db`)  
- Auto-syncs to `applicants.csv` after every update.  

✅ **Export & Import Support**  
- One-click CSV export.  
- Ready for bulk CSV imports (5000+ rows supported).  

✅ **Responsive Dark Theme**  
- Modern interface styled with Tailwind-like CSS and gradients.  

---

## ⚙️ Tech Stack

| Layer | Technology |
|--------|-------------|
| **Backend** | Python (Flask) |
| **Database** | SQLite3 |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Charts & Visuals** | Chart.js |
| **Data Handling** | Pandas |
| **Storage** | CSV + Local Database |

---

## 🧠 How the Scoring Works

The AI logic is a **weighted scoring system** that simulates machine learning reasoning:

```python
income_factor = min(income / 1000000, 1) * 30
debt_factor = max(0, 30 - min(debt / 100000, 1) * 30)
credit_factor = (credit_history / 10) * 30
age_factor = (1 - abs(age - 35) / 70) * 10
score = income_factor + debt_factor + credit_factor + age_factor
Score Range	Category	Note
80 – 100	Excellent	Highly creditworthy
60 – 79	Good	Low risk
40 – 59	Average	Moderate risk
0 – 39	Poor	High risk – needs improvement

🧩 Installation & Setup
1️⃣ Clone the Repository
bash
Copy code
git clone https://github.com/DHARUN-1705/CREDIT-SCORING-SYSTEM.git
cd CREDIT-SCORING-SYSTEM
2️⃣ Create a Virtual Environment
bash
Copy code
python -m venv venv
3️⃣ Activate It
🪟 Windows:
bash
Copy code
venv\Scripts\activate
🐧 macOS / Linux:
bash
Copy code
source venv/bin/activate
4️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
5️⃣ Run the Application
bash
Copy code
python app.py
Your app will be live at → http://127.0.0.1:5000

📊 Project Structure
php
Copy code
CREDIT-SCORING-SYSTEM/
│
├── app.py                # Main Flask Application
├── requirements.txt      # Dependencies
├── applicants.csv        # Auto-synced CSV (after first entry)
├── credit_data.db        # SQLite Database
│
├── static/
│   ├── style.css         # Custom Dark Theme Styling
│   └── main.js           # Chart.js Logic + Delete Functions
│
└── templates/
    ├── index.html        # Applicant Entry Page
    └── dashboard.html    # Dashboard View
🧰 Example CSV Data
csv
Copy code
name,income,debt,credit_history,age
Aarav Kumar,75000,15000,8,29
Meena Raj,45000,25000,6,34
Dharun Senthil,120000,10000,9,25
Gugan Prabhu,38000,12000,5,31
Kamaleshwaran A,95000,40000,7,28
🖼️ Screenshots
Dashboard	Credit Table

📝 (Add your own screenshots in a /screenshots folder and update these links.)

🤝 Contributing
Pull requests are welcome!
If you’d like to add a feature (like PDF report generation or ML integration), fork the repo and submit a PR.

🧾 License
This project is licensed under the MIT License – feel free to use and modify it.

🧑‍💻 Author
Dharun Senthilkumar
🎓 B.Tech in Artificial Intelligence & Data Science
📍 Vellalar College of Engineering and Technology
💬 “Dream big, build real.”

🌐 Connect
🔗 GitHub: @DHARUN-1705
📧 Email: Add your email here if you want contact

yaml
Copy code

---

### 💡 How to Use It

1. Create a new file in your repo:  
   → `CREDIT-SCORING-SYSTEM/README.md`

2. Paste the above content.

3. (Optional) Add:
   - A `preview.png` or screenshots folder
   - Your GitHub email or LinkedIn link

4. Commit and push:
   ```bash
   git add README.md
   git commit -m "Added detailed project README"
   git push origin main
