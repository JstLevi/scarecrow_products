# 🎃 SCARECROW — Product Management API
### IT322 Laboratory 4 | Group: SCARECROW

---

## 📁 Project Structure

```
scarecrow_products/
├── manage.py
├── scarecrow/
│   ├── __init__.py
│   ├── settings.py       ← REST_FRAMEWORK versioning + drf-spectacular config
│   ├── urls.py           ← API routes + Swagger endpoints
│   └── wsgi.py
└── products/
    ├── __init__.py
    ├── apps.py
    ├── models.py         ← Product model (6 fields + __str__)
    ├── serializers.py    ← Validation: price, rating, stock
    ├── views.py          ← ModelViewSet (full CRUD)
    ├── urls.py           ← DefaultRouter
    └── tests.py          ← 5 automated tests
```

---

## ⚙️ SETUP INSTRUCTIONS

### 1. Create & activate virtual environment
```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

### 2. Install dependencies
```bash
pip install django djangorestframework drf-spectacular
```

### 3. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Start the server
```bash
python manage.py runserver
```

---

## 🌐 API ENDPOINTS

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/v1/products/` | List all products |
| POST | `/api/v1/products/` | Create a product |
| GET | `/api/v1/products/{id}/` | Get a single product |
| PUT | `/api/v1/products/{id}/` | Full update |
| PATCH | `/api/v1/products/{id}/` | Partial update |
| DELETE | `/api/v1/products/{id}/` | Delete a product |
| GET | `/api/docs/` | Swagger UI |

---

## ✅ Valid POST Example (use in Swagger or Postman)
```json
{
  "name": "SCARECROW Smartwatch",
  "description": "Premium smartwatch by SCARECROW team.",
  "price": "1999.99",
  "stock": 50,
  "category": "electronics",
  "rating": 4.5
}
```

## ❌ Invalid POST Example (triggers validation error)
```json
{
  "name": "Broken Product",
  "description": "This will fail.",
  "price": "-500",
  "stock": 10,
  "category": "other",
  "rating": 9.9
}
```

Expected response:
```json
{
  "price": ["Price must not be negative."],
  "rating": ["Rating must be between 1 and 5."]
}
```

---

## 🧪 RUNNING AUTOMATED TESTS

```bash
python manage.py test
```

Expected output:
```
Found 5 test(s).
.....
----------------------------------------------------------------------
Ran 5 tests in 0.XXXs

OK
```

---

## 📋 GIT SETUP & COMMIT WORKFLOW

```bash
# 1. Initialize repository
git init

# 2. Add .gitignore
echo "venv/
__pycache__/
*.pyc
db.sqlite3
.env" > .gitignore

# 3. Commit 1 — Initial model setup
git add .
git commit -m "Initial model setup - SCARECROW Product Management"

# 4. Make a small change (e.g., add a comment) then:
# Commit 2 — Serializer & validation
git add products/serializers.py
git commit -m "Added serializer with price, rating, and stock validation"

# 5. Commit 3 — Swagger & tests
git add .
git commit -m "Implemented Swagger documentation and automated tests"

# 6. View git log
git log --oneline
```

---

## 🔍 MODEL FIELDS

| Field | Type | Description |
|-------|------|-------------|
| `name` | CharField | Product name |
| `description` | TextField | Product description |
| `price` | DecimalField | Price (must be ≥ 0) |
| `stock` | PositiveIntegerField | Units available (must be ≥ 0) |
| `category` | CharField | Category (choices) |
| `rating` | FloatField | Rating (1.0 – 5.0) |
| `created_at` | DateTimeField | Auto timestamp |
| `updated_at` | DateTimeField | Auto timestamp |

---

## 🎥 VIDEO DEMO CHECKLIST

- [ ] Introduce all group members
- [ ] Explain the Product Management concept
- [ ] Show `GET /api/v1/products/` in browser/Postman
- [ ] Perform a successful POST (201)
- [ ] Show a validation error (400)
- [ ] Open `http://127.0.0.1:8000/api/docs/` (Swagger)
- [ ] Run `python manage.py test` → show OK
- [ ] Show `git log --oneline`
- [ ] Explain task division

---

*SCARECROW Group — IT322 Laboratory 4*
