# 🏥 Healthcare Backend API

A RESTful backend for a healthcare application built with **Django**, **Django REST Framework**, **PostgreSQL**, and **JWT Authentication**.

---

## 🚀 Tech Stack

| Technology | Purpose |
|---|---|
| Django 4.2 | Web framework |
| Django REST Framework | API layer |
| djangorestframework-simplejwt | JWT authentication |
| PostgreSQL | Database |
| psycopg2-binary | PostgreSQL adapter |
| django-cors-headers | CORS support |
| python-dotenv | Environment variables |

---

## 📁 Project Structure

```
whatbytes/
├── manage.py
├── requirements.txt
├── .env                    ← your local config (not committed)
├── .env.example            ← template
├── healthcare/             ← Django project package
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── utils.py            ← custom exception handler
├── accounts/               ← Auth app (register, login)
├── patients/               ← Patient CRUD
├── doctors/                ← Doctor CRUD
└── mappings/               ← Patient-Doctor mapping
```

---

## ⚙️ Setup Instructions

### 1. Prerequisites
- Python 3.10+
- PostgreSQL installed and running
- `pip` or a virtual environment tool

### 2. Clone & navigate
```bash
git clone <repo-url>
cd whatbytes
```

### 3. Create a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure environment variables
Copy `.env.example` to `.env` and fill in your values:
```bash
cp .env.example .env
```

```env
SECRET_KEY=your-super-secret-django-key
DEBUG=True
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=yourpassword
DB_HOST=localhost
DB_PORT=5432
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 6. Create the PostgreSQL database
```sql
CREATE DATABASE healthcare_db;
```

### 7. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Create a superuser (optional)
```bash
python manage.py createsuperuser
```

### 9. Start the development server
```bash
python manage.py runserver
```

The API is now available at `http://127.0.0.1:8000/`

---

## 🔐 Authentication

All protected endpoints require a `Bearer` token in the `Authorization` header:

```
Authorization: Bearer <access_token>
```

Tokens are obtained from the `/api/auth/login/` endpoint.

---

## 📡 API Reference

### Auth Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/auth/register/` | No | Register a new user |
| POST | `/api/auth/login/` | No | Login and get JWT tokens |

#### POST `/api/auth/register/`
```json
// Request
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepass123"
}

// Response 201
{
  "success": true,
  "message": "User registered successfully.",
  "user": { "id": 1, "name": "John Doe", "email": "john@example.com" },
  "tokens": { "access": "...", "refresh": "..." }
}
```

#### POST `/api/auth/login/`
```json
// Request
{ "email": "john@example.com", "password": "securepass123" }

// Response 200
{
  "success": true,
  "message": "Login successful.",
  "user": { "id": 1, "name": "John Doe", "email": "john@example.com" },
  "tokens": { "access": "...", "refresh": "..." }
}
```

---

### Patient Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/patients/` | ✅ | Create a patient |
| GET | `/api/patients/` | ✅ | List your patients |
| GET | `/api/patients/<id>/` | ✅ | Get a specific patient |
| PUT | `/api/patients/<id>/` | ✅ | Update a patient |
| DELETE | `/api/patients/<id>/` | ✅ | Delete a patient |

#### POST `/api/patients/`
```json
// Request
{
  "name": "Jane Smith",
  "age": 35,
  "gender": "F",
  "contact": "+91-9876543210",
  "address": "123 Main St",
  "medical_history": "Diabetes, Hypertension"
}
```
> `gender` values: `"M"` (Male), `"F"` (Female), `"O"` (Other)

---

### Doctor Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/doctors/` | ✅ | Create a doctor |
| GET | `/api/doctors/` | ✅ | List all doctors |
| GET | `/api/doctors/<id>/` | ✅ | Get a specific doctor |
| PUT | `/api/doctors/<id>/` | ✅ | Update a doctor |
| DELETE | `/api/doctors/<id>/` | ✅ | Delete a doctor |

#### POST `/api/doctors/`
```json
{
  "name": "Dr. Alice Brown",
  "specialization": "Cardiology",
  "contact": "+91-9123456789",
  "email": "alice@hospital.com",
  "experience_years": 10,
  "available": true
}
```

---

### Patient-Doctor Mapping Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/mappings/` | ✅ | Assign a doctor to a patient |
| GET | `/api/mappings/` | ✅ | List all mappings |
| GET | `/api/mappings/<patient_id>/` | ✅ | Get all doctors for a patient |
| DELETE | `/api/mappings/delete/<id>/` | ✅ | Remove a mapping |

#### POST `/api/mappings/`
```json
{
  "patient": 1,
  "doctor": 2,
  "notes": "Initial consultation"
}
```

---

## 🛡️ Error Handling

All errors return a consistent JSON envelope:

```json
{
  "success": false,
  "status_code": 400,
  "error": { ... }
}
```

---

## 🗄️ Database Schema

```
users              patients           doctors           patient_doctor_mappings
─────────────      ──────────────     ──────────────    ───────────────────────
id (PK)            id (PK)            id (PK)           id (PK)
name               name               name              patient_id (FK)
email (unique)     age                specialization    doctor_id (FK)
password           gender             contact           notes
is_active          contact            email (unique)    assigned_at
created_at         address            experience_years
                   medical_history    available
                   created_by (FK)    created_at
                   created_at         updated_at
                   updated_at
```

---

## 🧪 Testing with Postman

1. Import a new collection in Postman
2. Register a user → copy the `access` token
3. Set `Authorization: Bearer <token>` in the collection headers
4. Test all endpoints as documented above

---

## 🔒 Security Notes

- Never commit `.env` to version control
- Set `DEBUG=False` in production
- Use a strong, unique `SECRET_KEY` in production
- Restrict `ALLOWED_HOSTS` to your production domain
