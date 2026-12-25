# studyflow

# video demo : https://youtu.be/XKozKKNHZvo

# Description:
    # StudyFlow
### A Student Productivity and Task Management Web Application

**StudyFlow** is a web-based student productivity application developed as my final project for Harvard University's CS50x: Introduction to Computer Science.

The application is designed to help students organize their academic activities, manage daily tasks, monitor their progress, and maintain a structured study routine through a centralized dashboard.

## Project Overview

Managing assignments, study schedules, and daily academic responsibilities can become difficult without proper organization. StudyFlow aims to address this problem by providing students with a simple and organized platform to manage their academic tasks.

The application provides a dashboard where users can manage their activities and keep track of their completed tasks. It uses a database to store user information and application data.

## Features

- **User Authentication:** Allows users to register and log in to their personal accounts.
- **Personalized Dashboard:** Provides a centralized dashboard for managing study activities.
- **Task Management:** Allows users to organize and manage their tasks.
- **Task Progress Tracking:** Keeps track of completed tasks and monitors productivity.
- **Database Integration:** Uses SQLite to store user information and application data.
- **Responsive Interface:** Uses Bootstrap to create a clean interface that adapts to different screen sizes.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite3 | Database management |
| HTML5 | Web page structure |
| CSS3 | Styling |
| Bootstrap 5 | Responsive user interface |
| Jinja2 | Dynamic HTML templates |

## Project Structure

```text
StudyFlow/
│
├── app.py
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   └── dashboard.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── instance/
│   └── database.db
│
├── requirements.txt
└── README.md
```

The structure above represents the intended organization of the application. Actual filenames and directories may differ.

## Installation and Setup

Follow these steps to run StudyFlow locally.

### 1. Clone the Repository

```bash
git clone https://github.com/me50/kushanreddy27-dotcom.git
```

### 2. Navigate to the Project Directory

```bash
cd kushanreddy27-dotcom
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

For macOS and Linux:

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
flask run
```

Open the local development address displayed in the terminal in your web browser.

## Database

StudyFlow uses SQLite3 as its database management system.

The database is used to store information required by the application, including user account details and task-related information.

## How to Use

1. Open the StudyFlow application.
2. Create a new account using the registration page.
3. Log in using your account credentials.
4. Access your personal dashboard.
5. Add and manage your study tasks.
6. Update task completion status.
7. Monitor your completed tasks through the dashboard.

## CS50x Final Project

This project was developed as the final project for:

**CS50x: Introduction to Computer Science**

Offered by Harvard University through HarvardX.

The project demonstrates the practical application of programming concepts, database management, web development, user authentication, and backend programming learned throughout the course.

## Future Improvements

- Study timetable management.
- Calendar integration.
- Task deadlines and reminders.
- Study analytics and productivity reports.
- Improved dashboard customization.

## Author

**Kushan Reddy**

GitHub: [kushanreddy27](https://github.com/kushanreddy27)

## Acknowledgements

- Harvard University and the CS50x teaching team for providing the course and learning resources.
- Flask documentation.
- Bootstrap documentation.
- Python documentation.

---

**StudyFlow - Organize Your Tasks. Track Your Progress. Improve Your Productivity.**
