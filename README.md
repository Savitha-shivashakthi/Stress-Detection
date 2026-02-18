# 🧠 Automated Stress Detection using Machine Learning

## 📌 Overview
This project is a **web-based Stress Detection System** that leverages **Machine Learning (ML)** techniques to predict a user's stress level based on survey/assessment inputs. It provides personalized **recommendations**, maintains a **user history**, and includes an **Admin Dashboard** for managing users, viewing reports, and analyzing trends.

The system is implemented using:
- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Django (Python)  
- **Database:** SQLite  
- **ML Models:** Support Vector Machine (SVM) & Random Forest  

---

## 🚀 Features
### 👤 User Module
- User Registration & Login  
- Stress Assessment Form (questionnaire)  
- Stress Level Prediction (Low / Moderate / High)  
- Personalized Recommendations & Coping Tips  
- View User History of Assessments  

### 🛠 Admin Module
- Admin Login with Dashboard  
- User Management (View/Delete users)  
- Assessment Management (View/Search)  
- Download Reports (PDF/CSV)  
- View Feedback from Users  
- System Settings  

### 📊 Analytics
- Daily & Weekly Stress Trends  
- Stress Distribution Chart (Pie/Bar)  
- Alerts for High Stress Cases  

---

## 🏗️ Project Structure

stress_detector/
│── core/ # Django app (models, views, urls, ML logic)
│ ├── ml_model/ # Pre-trained ML model, scaler, encoder
│ ├── templates/ # HTML templates (user & admin)
│ ├── static/ # CSS, JS, images
│── db.sqlite3 # SQLite database
│── manage.py # Django entry point
│── requirements.txt # Python dependencies
│── README.md # Project documentation


---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/stress-detector.git
   cd stress-detector


Create & activate a virtual environment

python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate  # On macOS/Linux


Install dependencies

pip install -r requirements.txt


Run migrations

python manage.py migrate


Create a superuser (Admin)

python manage.py createsuperuser


Run the development server

python manage.py runserver


Access the app

User Portal → http://127.0.0.1:8000/

Admin Dashboard → http://127.0.0.1:8000/admin/