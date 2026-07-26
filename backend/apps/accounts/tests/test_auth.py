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
class TestLogout:
    def test_logout_success(self, api_client, create_user):
        create_user(email="logout@example.com")
        login_response = api_client.post(reverse("auth:login"), {
            "email": "logout@example.com",
            "password": "testpass123",
        })
        refresh_token = login_response.data["refresh"]
        api_client.force_authenticate(user=User.objects.get(email="logout@example.com"))
        response = api_client.post(reverse("auth:logout"), {"refresh": refresh_token})
        assert response.status_code == status.HTTP_204_NO_CONTENT

    def test_logout_invalid_token(self, api_client, create_user):
        user = create_user(email="logout2@example.com")
        api_client.force_authenticate(user=user)
        response = api_client.post(reverse("auth:logout"), {"refresh": "bad-token"})
        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_logout_unauthenticated(self, api_client):
        response = api_client.post(reverse("auth:logout"), {"refresh": "token"})
        assert response.status_code == status.HTTP_401_UNAUTHORIZED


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
