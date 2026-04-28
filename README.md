# GlowwMode SaaS Platform

A Fitness and Wellness web application built with Python, Flask, PostgreSQL, SQLAlchemy, Flask-Login, Bootstrap 5, and Vanilla JavaScript.

---

## Introduction

GlowwMode is a server-rendered, role-based fitness and wellness platform. It allows normal users to access workout content, nutrition plans, and admin-posted motivational messages while managing their personal fitness and health profile. Admins can manage all platform content, post messages, and view detailed user profiles.

---

## Main Features

### User Features
- Register, login, and logout securely
- View personalised dashboard with a combined workout and nutrition content feed
- View admin-posted wellness messages
- Browse all workouts (video and audio)
- Browse all nutrition plans (PDF and image)
- Manage personal fitness and health profile
- Change password

### Admin Features
- Login through the shared login page
- View KPI dashboard showing total users, workouts, nutrition plans, and messages
- Manage users - view table and detailed individual profiles
- Add, edit, and archive workouts (MP4, MP3)
- Add, edit, and archive nutrition plans (PDF, PNG, JPG, JPEG)
- Post, edit, and archive wellness messages with optional image attachments
- Soft-delete (archive) all content rather than hard-deleting

### Technical Features
- Server-rendered Flask application using Jinja2 templates (not a SPA)
- MVC-style folder organisation with Flask Blueprints
- Role-based access control using `@admin_required` decorator
- Password hashing using Werkzeug
- Local file uploads with extension validation
- Auto-creation of default admin on startup
- BMI auto-calculation from height and weight inputs

---

## Architecture Overview

### Why MVC-style Flask instead of a SPA?
Flask's server-rendered approach keeps the codebase simple, beginner-friendly, and easy to reason about. All page rendering happens server-side, removing the need for a separate API layer and a JavaScript framework.

### Pattern Explanation

```
Controllers (Blueprints)
    └── Receive HTTP requests, call models, render templates

Models (SQLAlchemy)
    └── Define database tables and relationships

Templates (Jinja2)
    └── Render HTML using data passed from controllers
```

### Why soft delete?
Content that is archived is hidden from users but remains in the database. This allows admins to restore it if needed and preserves historical data integrity.

### Architecture Diagram

```
Browser
  │
  ▼
Flask Application (Gunicorn in production)
  ├── auth_bp    → /register, /login, /logout
  ├── user_bp    → /dashboard, /workouts, /nutrition-plans, /messages, /profile
  └── admin_bp   → /admin/dashboard, /admin/users, /admin/workouts, ...
  │
  ▼
SQLAlchemy ORM
  │
  ▼
PostgreSQL Database
  │
  ▼
Static File Storage (local in Phase-1, S3 in Phase-2)
```

---

## Folder Structure

```
app/
├── main.py                     # App factory, blueprint registration, auto-admin
├── config.py                   # Configuration classes (dev / prod)
│
├── controllers/
│   ├── auth_routes.py          # Registration, login, logout
│   ├── user_routes.py          # User dashboard, content pages, profile
│   └── admin_routes.py         # Admin dashboard, CRUD for all content types
│
├── models/
│   ├── user.py                 # User model with password helpers
│   ├── user_profile.py         # Fitness and wellness profile data
│   ├── workout.py              # Workout content model
│   ├── nutrition_plan.py       # Nutrition plan content model
│   └── message.py              # Admin message model
│
├── templates/
│   ├── auth/                   # login.html, register.html
│   ├── user/                   # base.html, header, footer, all user pages
│   └── admin/                  # base.html, header, footer, all admin pages
│
├── static/
│   ├── css/                    # common.css, user.css, admin.css
│   ├── js/                     # user.js, admin.js
│   ├── uploads/                # workouts/, nutrition/, messages/
│   └── sample_media/           # sample media files used for seeding and testing
│
├── utils/
│   ├── decorators.py           # @admin_required decorator
│   └── file_helpers.py         # save_file(), delete_file()
│
├── reset_db.py                 # Drop and recreate all tables
├── seed.py                     # Populate with dummy data
└── requirements.txt

```

---

## Database Design

| Table | Purpose |
|---|---|
| `users` | Stores core authentication data: username, email, password hash, role |
| `user_profiles` | Stores all fitness, physical, and wellness details linked 1:1 to a user |
| `workouts` | Stores workout titles, captions, file paths, and archive status |
| `nutrition_plans` | Stores nutrition plan titles, captions, file paths, and archive status |
| `messages` | Stores admin-posted wellness messages with optional images |

All content tables include `is_archived` for soft deletion and `created_at` / `updated_at` timestamps.

---

## User Workflow

1. **Register** at `/register` with username, email, and password
2. **Login** at `/login` with email and password
3. **Dashboard** at `/dashboard` shows a combined workout + nutrition feed on the left, and admin messages on the right
4. **Navigate** using the top navbar to Workouts, Nutrition Plans, or Messages
5. **Profile** - click username dropdown → My Profile to update personal details, fitness data, and change password
6. **Logout** via the dropdown menu

---

## Admin Workflow

1. **Login** using admin credentials (default: `admin@example.com` / `Admin@123`)
2. **Dashboard** shows 4 KPI cards - click any to navigate to the management page
3. **Manage Users** - view all users in a table, click View Details for full profile
4. **Manage Workouts** - add new workouts (MP4/MP3), edit existing, archive/restore
5. **Manage Nutrition Plans** - add plans (PDF/image), edit, archive/restore
6. **Manage Messages** - write formatted messages with optional images, archive/restore
7. **Archive** is togglable - archived content is hidden from users but never deleted

---

## UI/UX Considerations

- **Bootstrap 5** provides a solid responsive base with minimal custom CSS required
- **User dashboard** uses a two-column layout: content feed on the left, messages on the right
- **Feed** is sorted newest-first with workout and nutrition cards shown together
- **Admin dashboard** is table-driven for quick data management
- **KPI cards** use gradient backgrounds for visual clarity and are clickable navigation links
- **Avatar circle** in the navbar shows the user's initial for a personal touch
- **Soft shadows** and **rounded corners** throughout for a modern minimal look
- **Auto-dismissing alerts** after 4 seconds using Bootstrap JS

---

## Local Setup

### 1. Create Virtual Environment

```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
cd app
pip install -r requirements.txt
```

### 3. Set Environment Variables

```bash
FLASK_ENV=development
SECRET_KEY=5j4g1674g6b4d6h87g6h31898dh489dh6dfh89dh49

# PostgreSQL connection string
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/fitness_db

# Default admin credentials
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=Admin@123
ADMIN_USERNAME=Admin
```

### 4. Create the Database

Ensure PostgreSQL is running and create the database:

```sql
CREATE DATABASE fitness_db;
```

### 5. Reset and Initialise the Database

```bash
cd app
python reset_db.py
```

### 6. Seed with Dummy Data (optional)

```bash
python seed.py
```

### 7. Run the Application

```bash
# Development
flask --app main run --debug

# Or directly
python main.py
```

Open your browser at: `http://localhost:5000`

**Default admin credentials:**
- Email: `admin@example.com`
- Password: `Admin@123`

---
