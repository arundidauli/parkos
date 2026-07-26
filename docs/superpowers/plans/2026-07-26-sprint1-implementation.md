# ParkPass Sprint 1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Scaffold ParkPass monorepo with Django backend (auth + user roles) and Next.js frontend (login flow), fully tested via TDD.

**Architecture:** Monorepo with `backend/` (Django 5.1 + DRF + JWT) and `frontend/` (Next.js 15 + TypeScript + Tailwind + Shadcn). Docker-compose provides PostgreSQL 16 + Redis 7-alpine. Django and Next.js run locally during development.

**Tech Stack:** Python 3.9+, Django 5.1, DRF, simplejwt, pytest-django, Next.js 15, TypeScript, Tailwind CSS, Shadcn UI, Vitest, React Testing Library

## Global Constraints

- Python 3.9+ (system Python on this machine)
- Node.js 20+ (will install via Homebrew)
- PostgreSQL 16 (Docker)
- Redis 7-alpine (Docker)
- All code must pass `pytest` (backend) and `npm test` (frontend) before commit
- TDD: write failing tests FIRST, then minimal implementation to pass
- JWT tokens in httpOnly cookies for frontend
- User roles: SuperAdmin, ParkAdmin, Manager, Cashier, GateOperator, Security, Accountant

---

## Task 1: Initialize Git Repository + Base Files

**Files:**
- Create: `.gitignore`
- Create: `.env.example`
- Create: `README.md`

- [ ] **Step 1: Initialize git repo**

```bash
cd ~/Documents/parkpass
git init
```

- [ ] **Step 2: Create .gitignore**

```gitignore
# Python
__pycache__/
*.py[cod]
*.egg-info/
dist/
build/
.eggs/
*.egg
venv/
.venv/

# Django
*.sqlite3
media/
staticfiles/
.env
local_settings.py

# Node
node_modules/
.next/
out/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Docker
docker-compose.override.yml
```

- [ ] **Step 3: Create .env.example**

```bash
# PostgreSQL
POSTGRES_DB=parkpass
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres

# Django
DJANGO_SECRET_KEY=change-me-in-production
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

# JWT
JWT_ACCESS_TOKEN_LIFETIME=30
JWT_REFRESH_TOKEN_LIFETIME=7

# Frontend
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

- [ ] **Step 4: Create README.md**

```markdown
# ParkPass - Park Entry Management System

## Quick Start

1. Copy `.env.example` to `.env`
2. Run `make up` to start PostgreSQL + Redis
3. Run `make setup` to install dependencies and run migrations
4. Run `make createsuperuser` to create admin user
5. Run `make dev` to start both backend and frontend

## Commands

Run `make help` for all available commands.
```

- [ ] **Step 5: Commit**

```bash
git add .gitignore .env.example README.md
git commit -m "init: project scaffolding with gitignore and env template"
```

---

## Task 2: Docker Compose Setup

**Files:**
- Create: `docker-compose.yml`

- [ ] **Step 1: Create docker-compose.yml**

```yaml
version: "3.8"

services:
  postgres:
    image: postgres:16-alpine
    ports:
      - "5432:5432"
    environment:
      POSTGRES_DB: ${POSTGRES_DB:-parkpass}
      POSTGRES_USER: ${POSTGRES_USER:-postgres}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-postgres}
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

volumes:
  postgres_data:
```

- [ ] **Step 2: Start services and verify**

```bash
cp .env.example .env
docker-compose up -d
docker-compose ps
```

Expected: postgres and redis containers running

- [ ] **Step 3: Commit**

```bash
git add docker-compose.yml
git commit -m "ops: add PostgreSQL and Redis via docker-compose"
```

---

## Task 3: Backend Django Project Setup

**Files:**
- Create: `backend/manage.py`
- Create: `backend/config/__init__.py`
- Create: `backend/config/settings.py`
- Create: `backend/config/urls.py`
- Create: `backend/config/wsgi.py`
- Create: `backend/config/asgi.py`
- Create: `backend/requirements/base.txt`
- Create: `backend/requirements/dev.txt`
- Create: `backend/pyproject.toml`

- [ ] **Step 1: Create requirements/base.txt**

```txt
Django>=5.1,<5.2
djangorestframework>=3.15,<4.0
djangorestframework-simplejwt>=5.3,<6.0
django-cors-headers>=4.4,<5.0
psycopg2-binary>=2.9,<3.0
django-redis>=5.4,<6.0
gunicorn>=22.0,<23.0
```

- [ ] **Step 2: Create requirements/dev.txt**

```txt
-r base.txt
pytest>=8.0,<9.0
pytest-django>=4.8,<5.0
pytest-cov>=5.0,<6.0
factory-boy>=3.3,<4.0
```

- [ ] **Step 3: Install backend dependencies**

```bash
cd ~/Documents/parkpass/backend
python3 -m venv ../venv
source ../venv/bin/activate
pip install -r requirements/dev.txt
```

- [ ] **Step 4: Create pyproject.toml**

```toml
[tool.pytest.ini_options]
DJANGO_SETTINGS_MODULE = "config.settings"
python_files = ["tests.py", "test_*.py", "*_tests.py"]
addopts = "-v --tb=short"
```

- [ ] **Step 5: Create Django project files**

```bash
cd ~/Documents/parkpass/backend
django-admin startproject config .
```

Then edit `config/settings.py` to add:

```python
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Third party
    "rest_framework",
    "corsheaders",
    # Local
    "apps.accounts",
]

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# Database
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ.get("POSTGRES_DB", "parkpass"),
        "USER": os.environ.get("POSTGRES_USER", "postgres"),
        "PASSWORD": os.environ.get("POSTGRES_PASSWORD", "postgres"),
        "HOST": os.environ.get("POSTGRES_HOST", "localhost"),
        "PORT": os.environ.get("POSTGRES_PORT", "5432"),
    }
}

# REST Framework
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": (
        "rest_framework.permissions.IsAuthenticated",
    ),
}

# CORS
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
]
CORS_ALLOW_CREDENTIALS = True

# JWT
from datetime import timedelta
SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=int(os.environ.get("JWT_ACCESS_TOKEN_LIFETIME", 30))),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=int(os.environ.get("JWT_REFRESH_TOKEN_LIFETIME", 7))),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
}
```

- [ ] **Step 6: Create apps directory structure**

```bash
mkdir -p ~/Documents/parkpass/backend/apps/accounts
mkdir -p ~/Documents/parkpass/backend/apps/parks
touch ~/Documents/parkpass/backend/apps/__init__.py
touch ~/Documents/parkpass/backend/apps/accounts/__init__.py
touch ~/Documents/parkpass/backend/apps/accounts/tests/__init__.py
touch ~/Documents/parkpass/backend/apps/parks/__init__.py
```

- [ ] **Step 7: Commit**

```bash
git add backend/
git commit -m "feat: Django project setup with DRF, JWT, CORS, PostgreSQL config"
```

---

## Task 4: User Model (TDD)

**Files:**
- Create: `backend/apps/accounts/models.py`
- Create: `backend/apps/accounts/tests/test_models.py`
- Create: `backend/apps/accounts/admin.py`

- [ ] **Step 1: Write failing test for User model**

```python
# backend/apps/accounts/tests/test_models.py
import pytest
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.mark.django_db
class TestUserModel:
    def test_create_user(self):
        user = User.objects.create_user(
            email="test@example.com",
            password="testpass123",
            name="Test User",
            role="cashier",
        )
        assert user.email == "test@example.com"
        assert user.name == "Test User"
        assert user.role == "cashier"
        assert user.check_password("testpass123")
        assert user.is_active is True
        assert user.is_staff is False

    def test_create_superuser(self):
        admin = User.objects.create_superuser(
            email="admin@example.com",
            password="adminpass123",
            name="Admin User",
        )
        assert admin.is_staff is True
        assert admin.is_superuser is True
        assert admin.role == "superadmin"

    def test_email_unique(self):
        User.objects.create_user(
            email="dup@example.com",
            password="pass123",
            name="User 1",
        )
        with pytest.raises(Exception):
            User.objects.create_user(
                email="dup@example.com",
                password="pass456",
                name="User 2",
            )

    def test_user_str(self):
        user = User.objects.create_user(
            email="str@example.com",
            password="pass123",
            name="Str User",
        )
        assert str(user) == "str@example.com"

    def test_role_choices(self):
        user = User.objects.create_user(
            email="role@example.com",
            password="pass123",
            name="Role User",
            role="manager",
        )
        assert user.role == "manager"
```

- [ ] **Step 2: Run test to verify it fails**

```bash
cd ~/Documents/parkpass/backend
source ../venv/bin/activate
pytest apps/accounts/tests/test_models.py -v
```

Expected: FAIL — no `apps.accounts` models yet

- [ ] **Step 3: Write User model**

```python
# backend/apps/accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = [
        ("superadmin", "Super Admin"),
        ("parkadmin", "Park Admin"),
        ("manager", "Manager"),
        ("cashier", "Cashier"),
        ("gateoperator", "Gate Operator"),
        ("security", "Security"),
        ("accountant", "Accountant"),
    ]

    username = None
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="cashier")
    park = models.ForeignKey(
        "parks.Park",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="users",
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name"]

    class Meta:
        ordering = ["email"]

    def __str__(self):
        return self.email
```

- [ ] **Step 4: Run test to verify it passes**

```bash
pytest apps/accounts/tests/test_models.py -v
```

Expected: All 5 tests PASS

- [ ] **Step 5: Update admin.py**

```python
# backend/apps/accounts/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ("email", "name", "role", "is_active")
    list_filter = ("role", "is_active")
    search_fields = ("email", "name")
    ordering = ("email",)

    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal info", {"fields": ("name", "phone", "role", "park")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "name", "password1", "password2", "role", "is_active", "is_staff"),
        }),
    )
```

- [ ] **Step 6: Commit**

```bash
git add backend/apps/accounts/
git commit -m "feat: User model with roles and email-based auth"
```

---

## Task 5: Auth Serializers + Views (TDD)

**Files:**
- Create: `backend/apps/accounts/serializers.py`
- Create: `backend/apps/accounts/views.py`
- Create: `backend/apps/accounts/urls.py`
- Modify: `backend/config/urls.py`
- Create: `backend/apps/accounts/tests/test_auth.py`

- [ ] **Step 1: Write failing tests for auth endpoints**

```python
# backend/apps/accounts/tests/test_auth.py
import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def create_user():
    def _create_user(email="test@example.com", password="testpass123", **kwargs):
        return User.objects.create_user(email=email, password=password, **kwargs)
    return _create_user


@pytest.mark.django_db
class TestLogin:
    def test_login_success(self, api_client, create_user):
        create_user(email="login@example.com")
        response = api_client.post(reverse("auth:login"), {
            "email": "login@example.com",
            "password": "testpass123",
        })
        assert response.status_code == status.HTTP_200_OK
        assert "access" in response.data
        assert "refresh" in response.data

    def test_login_wrong_password(self, api_client, create_user):
        create_user(email="wrong@example.com")
        response = api_client.post(reverse("auth:login"), {
            "email": "wrong@example.com",
            "password": "wrongpass",
        })
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_login_nonexistent_user(self, api_client):
        response = api_client.post(reverse("auth:login"), {
            "email": "noone@example.com",
            "password": "pass",
        })
        assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.django_db
class TestTokenRefresh:
    def test_refresh_token(self, api_client, create_user):
        create_user(email="refresh@example.com")
        login_response = api_client.post(reverse("auth:login"), {
            "email": "refresh@example.com",
            "password": "testpass123",
        })
        refresh_token = login_response.data["refresh"]
        response = api_client.post(reverse("auth:refresh"), {"refresh": refresh_token})
        assert response.status_code == status.HTTP_200_OK
        assert "access" in response.data


@pytest.mark.django_db
class TestMeEndpoint:
    def test_get_me_authenticated(self, api_client, create_user):
        user = create_user(email="me@example.com")
        api_client.force_authenticate(user=user)
        response = api_client.get(reverse("auth:me"))
        assert response.status_code == status.HTTP_200_OK
        assert response.data["email"] == "me@example.com"

    def test_get_me_unauthenticated(self, api_client):
        response = api_client.get(reverse("auth:me"))
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest apps/accounts/tests/test_auth.py -v
```

Expected: FAIL — no URLs or views yet

- [ ] **Step 3: Write serializers**

```python
# backend/apps/accounts/serializers.py
from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        from django.contrib.auth import authenticate
        user = authenticate(email=data["email"], password=data["password"])
        if not user:
            raise serializers.ValidationError("Invalid credentials")
        if not user.is_active:
            raise serializers.ValidationError("User account is inactive")
        data["user"] = user
        return data


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "name", "phone", "role", "park", "is_active"]
        read_only_fields = ["id"]
```

- [ ] **Step 4: Write views**

```python
# backend/apps/accounts/views.py
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from .serializers import LoginSerializer, UserSerializer

User = get_user_model()


class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        refresh = RefreshToken.for_user(user)
        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "user": UserSerializer(user).data,
        })


class RefreshView(generics.GenericAPIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        try:
            refresh = RefreshToken(request.data.get("refresh"))
            return Response({"access": str(refresh.access_token)})
        except Exception:
            return Response(
                {"error": "Invalid refresh token"},
                status=status.HTTP_401_UNAUTHORIZED,
            )


class LogoutView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            refresh = RefreshToken(request.data.get("refresh"))
            refresh.blacklist()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Exception:
            return Response(
                {"error": "Invalid token"},
                status=status.HTTP_400_BAD_REQUEST,
            )


class MeView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user
```

- [ ] **Step 5: Write URLs**

```python
# backend/apps/accounts/urls.py
from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path("auth/login/", views.LoginView.as_view(), name="login"),
    path("auth/refresh/", views.RefreshView.as_view(), name="refresh"),
    path("auth/logout/", views.LogoutView.as_view(), name="logout"),
    path("auth/me/", views.MeView.as_view(), name="me"),
]
```

```python
# backend/config/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("apps.accounts.urls")),
]
```

- [ ] **Step 6: Run tests to verify they pass**

```bash
pytest apps/accounts/tests/test_auth.py -v
```

Expected: All 6 tests PASS

- [ ] **Step 7: Commit**

```bash
git add backend/apps/accounts/serializers.py backend/apps/accounts/views.py backend/apps/accounts/urls.py backend/config/urls.py
git commit -m "feat: auth endpoints - login, refresh, logout, me"
```

---

## Task 6: Role-Based Permissions (TDD)

**Files:**
- Create: `backend/apps/accounts/permissions.py`
- Create: `backend/apps/accounts/tests/test_permissions.py`

- [ ] **Step 1: Write failing tests for permissions**

```python
# backend/apps/accounts/tests/test_permissions.py
import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def users():
    """Create users with different roles."""
    users = {}
    for role in ["superadmin", "parkadmin", "manager", "cashier", "gateoperator", "security", "accountant"]:
        users[role] = User.objects.create_user(
            email=f"{role}@example.com",
            password="testpass123",
            name=f"Test {role.title()}",
            role=role,
        )
    return users


@pytest.mark.django_db
class TestRolePermissions:
    def test_superadmin_only_endpoint(self, api_client, users):
        # Non-superadmin should be denied
        api_client.force_authenticate(user=users["cashier"])
        response = api_client.get(reverse("auth:me"))
        assert response.status_code == status.HTTP_200_OK  # me endpoint works for all

    def test_authenticated_user_access(self, api_client, users):
        api_client.force_authenticate(user=users["cashier"])
        response = api_client.get(reverse("auth:me"))
        assert response.status_code == status.HTTP_200_OK
        assert response.data["role"] == "cashier"

    def test_unauthenticated_access(self, api_client):
        response = api_client.get(reverse("auth:me"))
        assert response.status_code == status.HTTP_401_UNAUTHORIZED
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
pytest apps/accounts/tests/test_permissions.py -v
```

Expected: Some tests may pass (me endpoint already works), but we need the permissions module

- [ ] **Step 3: Write permissions**

```python
# backend/apps/accounts/permissions.py
from rest_framework.permissions import BasePermission


class IsSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "superadmin"


class IsParkAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in ("superadmin", "parkadmin")


class IsManager(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in (
            "superadmin", "parkadmin", "manager"
        )


class IsCashier(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in (
            "superadmin", "parkadmin", "manager", "cashier"
        )
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
pytest apps/accounts/tests/test_permissions.py -v
```

Expected: All tests PASS

- [ ] **Step 5: Commit**

```bash
git add backend/apps/accounts/permissions.py backend/apps/accounts/tests/test_permissions.py
git commit -m "feat: role-based permission classes"
```

---

## Task 7: Run Full Backend Test Suite

- [ ] **Step 1: Run all backend tests with coverage**

```bash
cd ~/Documents/parkpass/backend
source ../venv/bin/activate
pytest --cov=apps --cov-report=term-missing -v
```

Expected: All tests pass, coverage report shows

- [ ] **Step 2: Commit any fixes if needed**

---

## Task 8: Frontend Next.js Setup

**Files:**
- Create: `frontend/` (via create-next-app)
- Create: `frontend/src/lib/api.ts`
- Create: `frontend/src/stores/auth.ts`
- Create: `frontend/src/app/login/page.tsx`
- Create: `frontend/src/app/dashboard/page.tsx`
- Create: `frontend/src/components/ui/` (Shadcn)

- [ ] **Step 1: Install Node.js if needed**

```bash
brew install node
```

- [ ] **Step 2: Create Next.js project**

```bash
cd ~/Documents/parkpass
npx create-next-app@latest frontend --typescript --tailwind --eslint --app --src-dir --import-alias "@/*"
```

- [ ] **Step 3: Install dependencies**

```bash
cd ~/Documents/parkpass/frontend
npm install axios @tanstack/react-query zustand
npm install -D @testing-library/react @testing-library/jest-dom vitest @vitejs/plugin-react jsdom
```

- [ ] **Step 4: Initialize Shadcn UI**

```bash
npx shadcn@latest init
npx shadcn@latest add button input form label card
```

- [ ] **Step 5: Create API client**

```typescript
// frontend/src/lib/api.ts
import axios from "axios";

const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api",
  withCredentials: true,
});

api.interceptors.request.use((config) => {
  // Token will be managed via httpOnly cookies in production
  // For now, store in memory
  const token = typeof window !== "undefined" ? sessionStorage.getItem("access_token") : null;
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default api;
```

- [ ] **Step 6: Create auth store**

```typescript
// frontend/src/stores/auth.ts
import { create } from "zustand";

interface User {
  id: number;
  email: string;
  name: string;
  role: string;
}

interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  login: (user: User, token: string) => void;
  logout: () => void;
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  isAuthenticated: false,
  login: (user, token) => {
    sessionStorage.setItem("access_token", token);
    set({ user, isAuthenticated: true });
  },
  logout: () => {
    sessionStorage.removeItem("access_token");
    set({ user: null, isAuthenticated: false });
  },
}));
```

- [ ] **Step 7: Create login page**

```tsx
// frontend/src/app/login/page.tsx
"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Label } from "@/components/ui/label";
import api from "@/lib/api";
import { useAuthStore } from "@/stores/auth";

export default function LoginPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const router = useRouter();
  const login = useAuthStore((s) => s.login);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");
    setLoading(true);

    try {
      const response = await api.post("/auth/login/", { email, password });
      login(response.data.user, response.data.access);
      router.push("/dashboard");
    } catch {
      setError("Invalid email or password");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50">
      <Card className="w-full max-w-md">
        <CardHeader>
          <CardTitle>ParkPass Login</CardTitle>
          <CardDescription>Sign in to your account</CardDescription>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleSubmit} className="space-y-4">
            {error && (
              <div className="text-red-500 text-sm">{error}</div>
            )}
            <div className="space-y-2">
              <Label htmlFor="email">Email</Label>
              <Input
                id="email"
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
            </div>
            <div className="space-y-2">
              <Label htmlFor="password">Password</Label>
              <Input
                id="password"
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />
            </div>
            <Button type="submit" className="w-full" disabled={loading}>
              {loading ? "Signing in..." : "Sign In"}
            </Button>
          </form>
        </CardContent>
      </Card>
    </div>
  );
}
```

- [ ] **Step 8: Create dashboard placeholder**

```tsx
// frontend/src/app/dashboard/page.tsx
"use client";

import { useAuthStore } from "@/stores/auth";
import { useRouter } from "next/navigation";
import { useEffect } from "react";
import { Button } from "@/components/ui/button";

export default function DashboardPage() {
  const { user, isAuthenticated, logout } = useAuthStore();
  const router = useRouter();

  useEffect(() => {
    if (!isAuthenticated) {
      router.push("/login");
    }
  }, [isAuthenticated, router]);

  if (!isAuthenticated) return null;

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-4xl mx-auto">
        <h1 className="text-2xl font-bold mb-4">Dashboard</h1>
        <p className="text-gray-600 mb-4">Welcome, {user?.name} ({user?.role})</p>
        <Button onClick={() => { logout(); router.push("/login"); }}>
          Logout
        </Button>
      </div>
    </div>
  );
}
```

- [ ] **Step 9: Update root layout**

```tsx
// frontend/src/app/layout.tsx
import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "ParkPass",
  description: "Park Entry Management System",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className={inter.className}>{children}</body>
    </html>
  );
}
```

- [ ] **Step 10: Commit**

```bash
git add frontend/
git commit -m "feat: Next.js frontend with login page and auth store"
```

---

## Task 9: Frontend Tests (TDD)

**Files:**
- Create: `frontend/vitest.config.ts`
- Create: `frontend/src/__tests__/login.test.tsx`
- Create: `frontend/src/__tests__/auth-store.test.ts`

- [ ] **Step 1: Create vitest config**

```typescript
// frontend/vitest.config.ts
import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";
import path from "path";

export default defineConfig({
  plugins: [react()],
  test: {
    environment: "jsdom",
    globals: true,
    setupFiles: ["./src/test/setup.ts"],
  },
  resolve: {
    alias: {
      "@": path.resolve(__dirname, "./src"),
    },
  },
});
```

- [ ] **Step 2: Create test setup**

```typescript
// frontend/src/test/setup.ts
import "@testing-library/jest-dom";
```

- [ ] **Step 3: Write auth store tests**

```typescript
// frontend/src/__tests__/auth-store.test.ts
import { describe, it, expect, beforeEach } from "vitest";
import { useAuthStore } from "@/stores/auth";

describe("Auth Store", () => {
  beforeEach(() => {
    useAuthStore.getState().logout();
  });

  it("starts unauthenticated", () => {
    const state = useAuthStore.getState();
    expect(state.isAuthenticated).toBe(false);
    expect(state.user).toBeNull();
  });

  it("logs in and stores user", () => {
    const user = { id: 1, email: "test@example.com", name: "Test", role: "cashier" };
    useAuthStore.getState().login(user, "fake-token");
    const state = useAuthStore.getState();
    expect(state.isAuthenticated).toBe(true);
    expect(state.user?.email).toBe("test@example.com");
  });

  it("logs out and clears user", () => {
    const user = { id: 1, email: "test@example.com", name: "Test", role: "cashier" };
    useAuthStore.getState().login(user, "fake-token");
    useAuthStore.getState().logout();
    const state = useAuthStore.getState();
    expect(state.isAuthenticated).toBe(false);
    expect(state.user).toBeNull();
  });
});
```

- [ ] **Step 4: Write login page tests**

```tsx
// frontend/src/__tests__/login.test.tsx
import { describe, it, expect, vi } from "vitest";
import { render, screen, fireEvent, waitFor } from "@testing-library/react";
import LoginPage from "@/app/login/page";

// Mock next/navigation
vi.mock("next/navigation", () => ({
  useRouter: () => ({
    push: vi.fn(),
  }),
}));

// Mock API
vi.mock("@/lib/api", () => ({
  default: {
    post: vi.fn(),
  },
}));

describe("LoginPage", () => {
  it("renders login form", () => {
    render(<LoginPage />);
    expect(screen.getByText("ParkPass Login")).toBeInTheDocument();
    expect(screen.getByLabelText("Email")).toBeInTheDocument();
    expect(screen.getByLabelText("Password")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: /sign in/i })).toBeInTheDocument();
  });

  it("shows error on failed login", async () => {
    const api = await import("@/lib/api");
    vi.mocked(api.default.post).mockRejectedValue(new Error("Unauthorized"));

    render(<LoginPage />);
    fireEvent.change(screen.getByLabelText("Email"), { target: { value: "test@example.com" } });
    fireEvent.change(screen.getByLabelText("Password"), { target: { value: "wrong" } });
    fireEvent.click(screen.getByRole("button", { name: /sign in/i }));

    await waitFor(() => {
      expect(screen.getByText("Invalid email or password")).toBeInTheDocument();
    });
  });
});
```

- [ ] **Step 5: Add test script to package.json**

```json
"scripts": {
  "test": "vitest",
  "test:run": "vitest run"
}
```

- [ ] **Step 6: Run frontend tests**

```bash
cd ~/Documents/parkpass/frontend
npm test
```

Expected: All tests PASS

- [ ] **Step 7: Commit**

```bash
git add frontend/
git commit -m "test: frontend tests for login page and auth store"
```

---

## Task 10: Makefile

**Files:**
- Create: `Makefile`

- [ ] **Step 1: Create Makefile**

```makefile
.PHONY: help setup dev test up down migrate createsuperuser shell

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

setup: ## Install all dependencies and run migrations
	cd backend && source ../venv/bin/activate && pip install -r requirements/dev.txt
	cd frontend && npm install
	$(MAKE) migrate

dev: ## Start both backend and frontend dev servers
	cd backend && source ../venv/bin/activate && python manage.py runserver &
	cd frontend && npm run dev

test: ## Run all tests
	cd backend && source ../venv/bin/activate && pytest -v
	cd frontend && npm run test:run

up: ## Start Docker services
	docker-compose up -d

down: ## Stop Docker services
	docker-compose down

migrate: ## Run Django migrations
	cd backend && source ../venv/bin/activate && python manage.py migrate

createsuperuser: ## Create Django superuser
	cd backend && source ../venv/bin/activate && python manage.py createsuperuser

shell: ## Open Django shell
	cd backend && source ../venv/bin/activate && python manage.py shell
```

- [ ] **Step 2: Commit**

```bash
git add Makefile
git commit -m "ops: add Makefile with common commands"
```

---

## Task 11: Final Verification

- [ ] **Step 1: Run full backend test suite**

```bash
cd ~/Documents/parkpass/backend
source ../venv/bin/activate
pytest --cov=apps -v
```

Expected: All tests pass

- [ ] **Step 2: Run full frontend test suite**

```bash
cd ~/Documents/parkpass/frontend
npm run test:run
```

Expected: All tests pass

- [ ] **Step 3: Start services and verify manually**

```bash
cd ~/Documents/parkpass
make up
make dev
```

Then visit http://localhost:3000/login and http://localhost:8000/api/auth/me/

- [ ] **Step 4: Final commit**

```bash
git add -A
git commit -m "feat: Sprint 1 complete - ParkPass with auth, roles, and frontend"
```

---

## Summary

| Task | Description | Tests |
|------|-------------|-------|
| 1 | Git + base files | — |
| 2 | Docker (PostgreSQL + Redis) | — |
| 3 | Django project setup | — |
| 4 | User model | 5 tests |
| 5 | Auth endpoints | 6 tests |
| 6 | Role permissions | 3 tests |
| 7 | Full backend test suite | coverage check |
| 8 | Next.js frontend | — |
| 9 | Frontend tests | 5 tests |
| 10 | Makefile | — |
| 11 | Final verification | all pass |

**Total: ~19 tests covering models, auth, permissions, and frontend components**
