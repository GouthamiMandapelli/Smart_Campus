
# 🎓 SmartCampus
### Smart Student Campus Management System

A simple and user-friendly web application developed to provide a digital campus experience using **Python and Django**.

SmartCampus brings essential campus information together in one place, featuring a clean interface, user authentication, dashboard and college announcements.

---

## 🌟 Overview

SmartCampus is an academic mini project designed to demonstrate how a college campus management application can be developed using Django.

The application provides a home page, role-based login interface, personalized dashboard and basic campus information.

## ✨ Key Features

| Feature | Description |
|---|---|
| 🏠 Home Page | Attractive landing page with campus information |
| 🔐 User Login | Login interface for Admin, Student and Faculty |
| 📊 Dashboard | Displays a personalized welcome message |
| 📅 Live Clock | Displays current date and time |
| 📢 Notice Board | Displays college announcements |
| 🚪 Logout | Secure session logout |
| ⚙️ Admin Panel | Built-in Django administration interface |

## 🛠️ Tech Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django"/>
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5"/>
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3"/>
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"/>
</p>

**Development Tools:** Visual Studio Code, Git and GitHub.

## 📂 Project Structure

```text
SmartCampus/
│
├── campus/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── templates/
│   ├── home.html
│   ├── login.html
│   └── dashboard.html
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

Follow these steps to run SmartCampus locally.

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/SmartCampus.git
```

**2. Navigate to the project directory**

```bash
cd SmartCampus
```

**3. Install Django**

```bash
pip install -r requirements.txt
```

**4. Apply database migrations**

```bash
python manage.py migrate
```

**5. Create an administrator account**

```bash
python manage.py createsuperuser
```

**6. Start the development server**

```bash
python manage.py runserver
```

**7. Open the application**

| Page | URL |
|---|---|
| Home | http://127.0.0.1:8000/ |
| Login | http://127.0.0.1:8000/login/ |
| Dashboard | http://127.0.0.1:8000/dashboard/ |
| Admin | http://127.0.0.1:8000/admin/ |

## 🔑 Authentication

- Create an administrator account using Django's superuser command.
- Use your created credentials to access the Admin login.
- Student and Faculty accounts require appropriate user setup.

**Note:** There are no default usernames or passwords.

## 🎯 Project Objectives

- Develop a basic web application using Django.
- Understand frontend and backend integration.
- Implement user authentication.
- Work with Django URL routing and templates.
- Build a simple and responsive dashboard.

## 🚀 Future Enhancements

- Student and faculty profile management.
- Attendance management.
- Course and timetable management.
- Examination and results management.
- Database-driven announcements.

## 👩‍💻 Developer

**Gouthami Mandapelli**

B.Tech – Computer Science and Engineering

GitHub: [@GouthamiMandapelli](https://github.com/GouthamiMandapelli)

---

<p align="center">
  Made with ❤️ using Python and Django
</p>
