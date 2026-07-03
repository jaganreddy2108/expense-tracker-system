

# 💰 Expense Tracker System

A full-stack Expense Tracking System built using **FastAPI**, **Streamlit**, and **MySQL**. This application helps users manage daily expenses, monitor spending habits, analyze expenses through interactive charts, and export reports.

---

## 🚀 Features

### 🏠 Dashboard
- Expense summary cards
- Total expenses
- Today's expenses
- Top spending category
- Budget overview
- Monthly expense trend
- Recent expenses

### 📝 Expense Management
- Add new expenses
- Update existing expenses
- Delete expenses
- Categorize expenses
- Add notes
- Date-wise expense management

### 📊 Analytics
- Category-wise expense analysis
- Pie chart
- Bar chart
- Summary table
- Total expense
- Average daily expense
- Export reports (CSV, Excel, PDF)

---

## 🛠 Tech Stack

### Frontend
- Streamlit
- Plotly
- Matplotlib
- Pandas

### Backend
- FastAPI
- Pydantic
- Uvicorn

### Database
- MySQL

### Other Libraries
- Requests
- ReportLab
- OpenPyXL

---

## 📂 Project Structure

```
expense_tracker_system/
│
├── backend/
├── frontend/
├── database/
├── tests/
├── docs/
├── screenshots/
│
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/jaganreddy2108/expense_tracker_system.git
```

### Move into the project

```bash
cd expense_tracker_system
```

### Create virtual environment

```bash
python -m venv .venv
```

### Activate virtual environment

Windows

```bash
.venv\Scripts\activate
```

Linux / Mac

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Backend

```bash
cd backend
uvicorn server:app --reload
```

Backend URL

```
http://127.0.0.1:8000
```

---

## ▶️ Run Frontend

```bash
cd frontend
streamlit run app.py
```

Frontend URL

```
http://localhost:8501
```

---

## 📸 Screenshots

### Dashboard

(Add dashboard screenshot here)

### Expense Management

(Add expense management screenshot here)

### Analytics

(Add analytics screenshot here)

---

## 📈 Future Enhancements

- User Authentication
- Multi-user Support
- Email Reports
- Monthly Budget Notifications
- Mobile Responsive UI
- Cloud Deployment

---

## 👨‍💻 Author

**Jagan Reddy**

Final Year Computer Science Engineering Student

---

## 📄 License

This project is licensed under the MIT License.