# 💼 FreelancerHub — Client & Project Management Tool

**Live Demo:** [https://freelancer-hub-yphy.onrender.com](https://freelancer-hub-yphy.onrender.com)

---

## The Problem

Freelancers — web developers, graphic designers, content writers, video editors — are managing their entire business across 5 different tools at the same time.

- Client details saved in WhatsApp or a notes app
- Project deadlines tracked in a random Excel sheet
- Invoices sitting in Gmail drafts
- Payment status remembered in their head
- Follow-ups forgotten because nothing is in one place

The result? Missed deadlines. Forgotten payments. Unprofessional client communication. Lost money.

There are big tools like HubSpot and Notion for this — but they are complex, expensive, and built for teams. A solo freelancer just needs something simple, fast, and focused.

**FreelancerHub solves this.** One place for everything a freelancer actually needs.

---

## What It Does

FreelancerHub is a full stack web application where freelancers can:

- **Add and manage clients** — name, email, phone, company
- **Create projects** under each client — title, description, deadline, budget, status
- **Track payments** for each project — amount, date, paid/unpaid/partial
- **See a live dashboard** — total clients, active projects, total earned, total unpaid amount at a glance

No complexity. No unnecessary features. Just the core things a freelancer checks every single day.

---

## Why This Matters

Every number on the dashboard is real data from the database. When you mark a payment as paid, the total earned goes up. When you add a project as in progress, the active project count goes up. The dashboard gives a freelancer a complete picture of their business in 5 seconds.

This is the difference between a freelancer who knows exactly where their money is — and one who has to dig through 5 apps to find out.

---

## Features

- User registration and login — every freelancer has their own private data
- Full CRUD for clients — add, view, edit, delete
- Full CRUD for projects — linked to clients, with deadline and budget tracking
- Payment tracking — log payments against projects, track paid/unpaid/partial status
- Dashboard with live summary — clients count, active projects, total earned, total unpaid
- Secure — each user only sees their own data, never another user's
- Fully deployed — accessible from any device, any browser, 24/7

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Django |
| Database | PostgreSQL |
| Frontend | HTML, CSS, Bootstrap 5 |
| Authentication | Django built-in auth |
| Deployment | Render |
| Version Control | Git, GitHub |

---

## How to Run Locally

**Step 1 — Clone the repo**
```bash
git clone https://github.com/Tanujadevim/freelancer-hub.git
cd freelancer-hub
```

**Step 2 — Create virtual environment**
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

**Step 3 — Install dependencies**
```bash
pip install -r requirements.txt
```

**Step 4 — Create .env file in root folder**
```
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=freelancerhub
DB_USER=root
DB_PASSWORD=your-mysql-password
DB_HOST=localhost
DB_PORT=3306
DATABASE_URL=sqlite:///db.sqlite3
```

**Step 5 — Run migrations**
```bash
python manage.py migrate
```

**Step 6 — Create superuser**
```bash
python manage.py createsuperuser
```

**Step 7 — Run server**
```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000` in your browser.

---

## Project Structure

```
freelancer-hub/
    config/              # Django project settings and URLs
    clients/             # Main app — models, views, forms, templates
        models.py        # Client, Project, Payment models
        views.py         # All views — auth, dashboard, CRUD
        forms.py         # ModelForms for all 3 models
        templates/       # All HTML templates
    manage.py
    requirements.txt
    Procfile
```

---

## Database Design

```
User
 └── Client (one user has many clients)
       └── Project (one client has many projects)
             └── Payment (one project has many payments)
```

This chain means: deleting a client automatically deletes all their projects and payments. Every query filters by the logged-in user so data is always private and secure.

---

## Screenshots

> Register → Login → Dashboard → Add Client → Add Project → Add Payment → See dashboard update

---

## Live Demo

Try it here: [https://freelancer-hub-yphy.onrender.com](https://freelancer-hub-yphy.onrender.com)

Register with any username and password to explore the full app.

> Note: This is hosted on Render's free plan. The app may take 30 seconds to wake up on first visit if it has been inactive. After that it works normally.

---

## Author

**Tanuja Devi Muthayalapalli**
Python Full Stack Developer
[GitHub](https://github.com/Tanujadevim) | [LinkedIn](https://linkedin.com/in/tanuja-devi-muthayalapalli)
