# Blood Donation Management System (Django)

A full-featured web app for managing blood donors and blood requests, built with
Python & Django.

## Features

- **User Authentication** — Register, Login, Logout (Django's built-in auth system)
- **Dashboard** — Live stats: total donors, available donors, pending/fulfilled
  requests, donor counts by blood group, recent activity
- **Donor CRUD** — Create, list (search + filter by blood group, paginated), view,
  update, delete donor records
- **Blood Request CRUD** — Create, list (filter by status, paginated), view, update,
  delete blood requests
- **Django Admin** — Manage everything from `/admin/` as well
- Clean, responsive UI (plain CSS, no frontend framework needed)

## Project Structure

```
blood_donation_system/
├── manage.py
├── requirements.txt
├── blood_donation_system/       # project settings/config
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── donors/                      # main app
    ├── models.py                 # Donor, BloodRequest models
    ├── forms.py                  # RegisterForm, DonorForm, BloodRequestForm
    ├── views.py                  # auth, dashboard, CRUD views
    ├── urls.py
    ├── admin.py
    ├── templates/donors/         # all HTML templates
    └── static/donors/css/        # stylesheet
```

## Setup Instructions

1. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations** (creates the SQLite database)
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser** (to access `/admin/`)
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. Open your browser at **http://127.0.0.1:8000/**

## Usage

- Visit `/register/` to create an account, or `/login/` if you already have one.
- Once logged in, you'll land on `/dashboard/` with an overview of donors and
  blood requests.
- `/donors/` — full CRUD for donor records (add, search, filter, edit, delete).
- `/requests/` — full CRUD for blood requests (add, filter by status, edit, delete).
- `/admin/` — Django's built-in admin panel (requires a superuser account).

## Notes / Before Deploying to Production

- Change `SECRET_KEY` in `blood_donation_system/settings.py` to a new, secret value.
- Set `DEBUG = False` and update `ALLOWED_HOSTS`.
- Switch from SQLite to PostgreSQL/MySQL for production use.
- Configure static file serving (e.g. WhiteNoise or a CDN) for production.

## Tech Stack

- Python 3 / Django 4.2+
- SQLite (default, swappable)
- Django's built-in authentication system
- Class-based generic views (ListView, DetailView, CreateView, UpdateView, DeleteView)
  for CRUD, function-based views for auth & dashboard
