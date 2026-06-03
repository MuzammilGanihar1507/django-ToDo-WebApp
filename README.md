# TickItOff

A simple and intuitive task management web application built with Django that helps users organize, complete, restore, and permanently delete tasks.

---

## Features

### Task Management
- Create new tasks
- Update existing tasks
- Delete tasks
- Mark tasks as completed

### Completed Tasks
- View all completed tasks
- Restore completed tasks back to active tasks
- Restore all completed tasks at once
- Move completed tasks to the deleted section

### Deleted Tasks
- View deleted tasks
- Restore deleted tasks
- Restore all deleted tasks
- Permanently delete individual tasks
- Permanently delete all deleted tasks

### Bulk Operations
- Mark all active tasks as completed
- Delete all active tasks
- Restore all completed tasks
- Restore all deleted tasks

---

## Tech Stack

- Python
- Django
- SQLite3
- Bootstrap 5

---

## Project Structure

```text
TickItOff/
│
├── base/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── myProject/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── static/
├── templates/
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Database Models

### TaskModel
Stores active tasks.

### CompletedModel
Stores completed tasks.

### DeletedModels
Stores deleted tasks before permanent removal.

Each task contains:

- Title
- Description
- Creation Timestamp
- Last Modified Timestamp

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/TickItOff.git
cd TickItOff
```

### 2. Create a Virtual Environment

```bash
python -m venv envDjango
```

### 3. Activate the Virtual Environment

#### Windows

```bash
envDjango\Scripts\activate
```

#### macOS / Linux

```bash
source envDjango/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply Migrations

```bash
python manage.py migrate
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

---

## Environment Configuration

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key
DEBUG=True
```

---

## Application Workflow

```text
Active Tasks
     │
     ├── Mark Complete ───► Completed Tasks
     │                          │
     │                          ├── Restore
     │                          │
     │                          └── Delete
     │
     └── Delete ───────────► Deleted Tasks
                                │
                                ├── Restore
                                │
                                └── Permanent Delete
```

---

## Screens

- Home Page
- Add Task Page
- Update Task Page
- Completed Tasks Page
- Deleted Tasks Page
- About Page

---

## Security Notes

- Sensitive configuration values are stored in environment variables.
- The `.env` file is excluded from version control.
- SQLite is used for local development.
- Production deployments should use `DEBUG=False`.

---

## Future Improvements

- User Authentication
- Task Categories
- Task Priorities
- Due Dates & Reminders
- Search and Filtering
- Dark Mode
- REST API Support
- PostgreSQL Integration
- Docker Deployment

---

## Learning Outcomes

This project demonstrates:

- Django Models
- Django Views
- URL Routing
- Template Inheritance
- CRUD Operations
- Database Migrations
- Bootstrap Integration
- Task State Management

---

## License

This project is intended for educational and portfolio purposes.

---

## Author

**Muzammil Ganihar**

Built with Django and Bootstrap as a learning project to practice full-stack web development and CRUD operations.
