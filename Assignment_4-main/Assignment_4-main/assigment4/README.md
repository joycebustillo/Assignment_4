# TechHire Premium Job Board API

A Django REST Framework API that implements field-level masking for premium features. The API allows users to browse job postings, with sensitive information (company name, salary, application link) only visible to Premium members.

## Features

✅ **Field-Level Masking**: Sensitive fields are masked for non-Premium users
✅ **JWT Authentication**: Secure token-based authentication
✅ **Premium Membership Tiers**: Basic and Premium user support
✅ **Advanced Search**: Search jobs by title and description
✅ **Location Filtering**: Filter jobs by location
✅ **Pagination**: Paginated results (10 jobs per page)
✅ **Ordering**: Results ordered by creation date (newest first)

## Project Structure

```
assigment4/
├── manage.py
├── db.sqlite3
├── core/                    # Django project settings
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── content/                 # Main application
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── management/
│   │   └── commands/
│   │       ├── import_articles.py
│   │       └── seed_jobs.py
│   └── migrations/
└── test_api.py             # API testing script
```

## Installation & Setup

### 1. Clone and Set Up Virtual Environment

```bash
cd assigment4
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux
```

### 2. Install Dependencies

```bash
pip install django djangorestframework djangorestframework-simplejwt django-filter
```

### 3. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Seed Database

```bash
python manage.py seed_jobs
```

This creates:
- **Basic User**: `username: basic_user` / `password: testpass123`
- **Premium User**: `username: premium_user` / `password: testpass123`
- **8 Sample Job Postings** with various locations and roles

### 5. Run Development Server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

### 1. Get JWT Token

**Request:**
```bash
POST /api/token/
Content-Type: application/json

{
  "username": "basic_user",
  "password": "testpass123"
}
```

**Response:**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### 2. List All Jobs

**Request (Anonymous - Fields Masked):**
```bash
GET /api/jobs/
```

**Request (Authenticated - Pass Header):**
```bash
GET /api/jobs/
Authorization: Bearer <access_token>
```

**Response (Anonymous/Basic User):**
```json
{
  "count": 8,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Senior Python Developer",
      "description": "We are looking for an experienced Python developer...",
      "location": "San Francisco, CA",
      "company_name": "🔒 Premium Feature",
      "salary_range": "🔒 Premium Feature",
      "application_link": "🔒 Premium Feature",
      "created_at": "2026-04-02T06:30:51.283338Z"
    }
  ]
}
```

**Response (Premium User):**
```json
{
  "count": 8,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Senior Python Developer",
      "description": "We are looking for an experienced Python developer...",
      "location": "San Francisco, CA",
      "company_name": "TechCorp Inc.",
      "salary_range": "$150,000 - $200,000",
      "application_link": "https://techcorp.com/careers/python-dev",
      "created_at": "2026-04-02T06:30:51.283338Z"
    }
  ]
}
```

### 3. Get Single Job

**Request:**
```bash
GET /api/jobs/{id}/
Authorization: Bearer <access_token>  # Optional
```

**Response:**
Same as list endpoint, but returns a single job object.

### 4. Search Jobs

**Request:**
```bash
GET /api/jobs/?search=Python
```

Searches in:
- Job title
- Job description

### 5. Filter by Location

**Request:**
```bash
GET /api/jobs/?location=San+Francisco,+CA
```

### 6. Pagination

**Request:**
```bash
GET /api/jobs/?page=2
GET /api/jobs/?page_size=20  # Default is 10
```

## How It Works

### Authentication Flow

1. **Anonymous/Basic User** → All Premium fields show: `"🔒 Premium Feature"`
2. **Authenticated Basic User** → JWT valid, but membership tier is "basic" → All Premium fields show: `"🔒 Premium Feature"`
3. **Authenticated Premium User** → JWT valid AND membership tier is "premium" → Real data displayed

### Field-Level Masking

The `JobPostingSerializer` uses custom `SerializerMethodField` for sensitive fields:

```python
def get_company_name(self, obj):
    return self._get_masked_field(obj.company_name)

def _get_masked_field(self, field_value):
    request = self.context.get('request')
    
    if not request or not request.user.is_authenticated:
        return "🔒 Premium Feature"
    
    if hasattr(request.user, 'userprofile'):
        if request.user.userprofile.membership_tier == 'premium':
            return field_value
    
    return "🔒 Premium Feature"
```

## Models

### UserProfile
- **user**: OneToOneField to Django User
- **membership_tier**: 'basic' or 'premium'
- **has_active_subscription**: Boolean flag

### JobPosting
- **title**: CharField (255 chars)
- **description**: TextField
- **location**: CharField (255 chars)
- **company_name**: CharField (255 chars) - **MASKED**
- **salary_range**: CharField (100 chars) - **MASKED**
- **application_link**: URLField - **MASKED**
- **created_at**: DateTimeField (auto-set, ordered by newest first)

## Testing

Run the included test suite to verify all features:

```bash
python test_api.py
```


## Admin Interface

Access the Django admin panel at `http://localhost:8000/admin/`

- **Username**: admin
- **Password**: (create superuser with `python manage.py createsuperuser`)

From here you can:
- Create new job postings
- Create new users and set their membership tier
- View and modify existing jobs

## Technology Stack

- **Django 6.0.3** - Web framework
- **Django REST Framework** - API framework
- **djangorestframework-simplejwt** - JWT authentication
- **django-filter** - Advanced filtering
- **SQLite3** - Database

## API Response Codes

- `200 OK` - Successful request
- `401 Unauthorized` - Invalid or missing JWT token
- `404 Not Found` - Job posting not found
- `500 Internal Server Error` - Server error

## Future Enhancements

- [ ] Role-based access control (RBAC)
- [ ] Email notifications for job matching
- [ ] User job bookmarks/favorites
- [ ] Company profile pages
- [ ] Job application tracking
- [ ] Advanced filters (salary range, job type, etc.)
- [ ] Rate limiting
- [ ] Caching for frequently accessed endpoints

## License

All rights reserved (TechHire Inc.)
