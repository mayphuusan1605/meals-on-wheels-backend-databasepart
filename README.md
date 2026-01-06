# Meals on Wheels – Backend (Database & Models)

## Project Overview
This repository contains the backend database design and Django models for the Meals on Wheels system.  
The focus of this part is on **database structure, relationships, and data integrity**, independent of frontend implementation.

The system supports:
- Member and caregiver management
- Partner kitchens and meal preparation planning
- Weekly menus and meals
- Order and delivery workflows
- Food safety tracking
- Member reassessment and eligibility review

## Tech Stack
- Python 3
- Django
- SQLite (development)
- Django ORM & migrations

> The database design is database-agnostic and can be migrated to MySQL for production use.

meals-on-wheels-backend/
├── users/ # Custom user model and roles
├── members/ # Members and caregivers
├── partners/ # Partner kitchens and meal plans
├── meals/ # Meals and weekly menus
├── orders/ # Orders and order items
├── delivery/ # Delivery workflow and status
├── foodsafety/ # Food safety and temperature logs
├── reassessment/ # Member reassessment and eligibility
├── merrymeal/ # Project settings
└── manage.py


---

## Database Design
- All tables are normalized to **Third Normal Form (3NF)**
- Relationships are enforced using primary and foreign keys
- Junction tables are used for many-to-many relationships
- Database changes are managed using Django migrations

---

## How to Run (Backend Only)
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver


Admin panel:

http://127.0.0.1:8000/admin/

Notes

.venv, db.sqlite3, and cache files are excluded from version control

SQLite is used for development and inspection

Database tables can be viewed using DB Browser for SQLite

## Project Structure
I’ve completed the backend **database part** of the Meals on Wheels system.
>
> What I’ve done:
> - Designed and implemented all database models using Django
> - Set up users, members, partners, meals, menus, orders, deliveries
> - Added food safety and reassessment tables
> - Verified everything using migrations and admin panel
>
> The GitHub repo contains **only clean backend code** (no virtual env or local database).
>
> What you should work on next:
> - Business logic (order assignment, delivery flow automation)
> - Views / APIs
> - Frontend or integration work
>
> You can clone the repo and run migrations locally to get started.
>
> Thanks!
