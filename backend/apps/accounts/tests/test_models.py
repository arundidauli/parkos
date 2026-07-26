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
