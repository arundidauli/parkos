# ParkPass Project Setup - Sprint 1 Design Spec

**Date:** 2026-07-26
**Scope:** Sprint 1 - Project setup, authentication, user roles
**Status:** Draft

---

## 1. Project Structure

```
parkpass/
├── backend/
│   ├── apps/
│   │   ├── accounts/          # User model, auth, roles
│   │   └── parks/             # Park model (placeholder)
│   ├── config/                # Django settings
│   ├── requirements/
│   │   ├── base.txt
│   │   ├── dev.txt
│   │   └── prod.txt
│   ├── manage.py
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.ts
│   └── next.config.js
├── docker-compose.yml         # PostgreSQL 16 + Redis 7-alpine
├── .env.example
├── Makefile                   # Common commands
├── .gitignore
└── README.md
```

**Docker services:** PostgreSQL 16, Redis 7-alpine (services only, Django runs locally).

---

## 2. Backend Design

### Stack
- Django 5.1 + Django REST Framework
- PostgreSQL via psycopg2
- Redis via django-redis (caching + future Celery broker)
- JWT via djangorestframework-simplejwt
- django-cors-headers for frontend CORS

### User Model (apps/accounts/models.py)

Custom user extending AbstractUser:
- `role`: choices - SuperAdmin, ParkAdmin, Manager, Cashier, GateOperator, Security, Accountant
- `park`: FK to Park model (nullable for SuperAdmin)
- `phone`: CharField, optional
- `is_active`: BooleanField (inherited)

### Auth Endpoints
- `POST /api/auth/login/` — returns JWT access + refresh tokens
- `POST /api/auth/refresh/` — returns new access token
- `POST /api/auth/logout/` — blacklists refresh token
- `GET /api/auth/me/` — returns current user profile

### Role Permissions
- `IsSuperAdmin` — SuperAdmin only
- `IsParkAdmin` — SuperAdmin or ParkAdmin
- `IsManager` — SuperAdmin, ParkAdmin, or Manager
- `IsCashier` — any authenticated user (POS access)

### Tests (TDD — write first)
- User creation with each role
- JWT login/logout/refresh
- Role-based access control on endpoints
- Duplicate email rejection
- Inactive user login rejection
- Password hashing verification

---

## 3. Frontend Design

### Stack
- Next.js 15 (App Router)
- TypeScript
- Tailwind CSS 4
- Shadcn UI
- Axios + React Query
- Zustand for auth state

### Pages (Sprint 1)
- `/login` — login form
- `/dashboard` — placeholder (redirects to login if unauthenticated)
- Layout with sidebar + header

### Auth Flow
- JWT tokens in httpOnly cookies (not localStorage)
- Axios interceptor adds Bearer token
- React Query for API calls
- Zustand stores user info + auth state

### Tests (TDD — write first)
- Login form renders correctly
- Form validation (email required, password required)
- Successful login redirects to dashboard
- Failed login shows error message
- Logout clears state

---

## 4. TDD Strategy

### Backend
- pytest + pytest-django
- Write tests FIRST, then implementation
- Aim for 90%+ coverage on Sprint 1 code
- Test models, auth, and permissions

### Frontend
- Vitest + React Testing Library
- Write component tests FIRST
- Mock API responses

### CI
- GitHub Actions runs pytest on push/PR

---

## 5. Environment Variables

```
# PostgreSQL
POSTGRES_DB=parkpass
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

# Redis
REDIS_URL=redis://localhost:6379/0

# Django
DJANGO_SECRET_KEY=dev-secret-key-change-in-production
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

# JWT
JWT_ACCESS_TOKEN_LIFETIME=30
JWT_REFRESH_TOKEN_LIFETIME=7

# Frontend
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

---

## 6. Makefile Commands

```makefile
# Backend
make migrate        # Run migrations
make createsuperuser # Create superuser
make test           # Run tests
make shell          # Django shell
make run            # Run dev server

# Frontend
make frontend-install  # npm install
make frontend-dev      # npm run dev
make frontend-test     # npm test

# Docker
make up             # docker-compose up -d
make down           # docker-compose down
make logs           # docker-compose logs -f
```

---

## Out of Scope (Sprint 1)
- Celery setup (added in Sprint 5)
- Park model implementation (Sprint 2)
- POS features (Sprint 3)
- QR generation (Sprint 4)
- Online booking portal (Sprint 6)
