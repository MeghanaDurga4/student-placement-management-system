# Student Placement Management System

## 📌 Project Overview

The **Student Placement Management System** is a web-based application developed to help students manage and track their placement applications efficiently.

The application allows students to add company details, track application statuses, update records, search and filter applications, and monitor their placement progress through a dashboard.

## 🎯 Objectives

- Simplify the process of tracking job and internship applications.
- Maintain placement application records in one place.
- Monitor application progress through different stages.
- Provide a simple and user-friendly dashboard.

## ✨ Features

- **Add Applications:** Add company names, job roles, application dates and other details.
- **View Applications:** Display all saved placement applications.
- **Update Status:** Change application status (Applied, Interview, Selected, Rejected).
- **Delete Applications:** Remove unwanted application records.
- **Search Applications:** Search for applications by company.
- **Filter Applications:** Filter applications based on their status.
- **Dashboard:** View total applications and status-wise statistics.
- **Form Validation:** Validate user inputs before submission.
- **Responsive UI:** Clean and user-friendly interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML | Page structure |
| CSS | Styling and layout |
| JavaScript | Client-side interactions |
| SQLite | Database management |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
student-placement-management-system/
│
├── app.py
├── database/
│   ├── init_db.py
│   └── check_db.py
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   ├── add.html
│   ├── applications.html
│   ├── dashboard.html
│   └── update.html
│
├── .gitignore
├── README.md
```

## ⚙️ How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/MeghanaDurga4/student-placement-management-system.git
```

### 2. Navigate to the Project Folder

```bash
cd student-placement-management-system
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Flask

```bash
pip install flask
```

### 6. Initialize the Database

```bash
python database/init_db.py
```

### 7. Run the Application

```bash
python app.py
```

### 8. Open in Browser

```text
http://127.0.0.1:5000
```

## 🗄️ Database

The application uses SQLite to store placement application details.

The database manages application records and supports adding, viewing, updating, searching, filtering and deleting records.

## 📚 What I Learned

- Building web applications using Python and Flask.
- Connecting Python applications with SQLite.
- Implementing CRUD (Create
