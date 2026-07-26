import pytest
from django.contrib.auth import get_user_model
from django.test import RequestFactory
from rest_framework.permissions import AllowAny

from apps.accounts.permissions import (
    IsCashier,
    IsGateOperator,
    IsManager,
    IsParkAdmin,
    IsSecurity,
    IsSuperAdmin,
)

User = get_user_model()


@pytest.fixture
def rf():
    return RequestFactory()


def _make_request(user):
    """Build a GET request with the given user."""
    request = RequestFactory().get("/test/")
    request.user = user
    return request


def _auth_user(role, email=None):
    email = email or f"{role}@example.com"
    return User.objects.create_user(
        email=email,
        password="testpass123",
        name=f"Test {role.title()}",
        role=role,
    )


@pytest.mark.django_db
class TestIsSuperAdmin:
    def test_superadmin_allowed(self):
        user = _auth_user("superadmin")
        perm = IsSuperAdmin()
        assert perm.has_permission(_make_request(user), None)

    @pytest.mark.parametrize("role", ["parkadmin", "manager", "cashier", "gateoperator", "security", "accountant"])
    def test_other_roles_denied(self, role):
        user = _auth_user(role)
        perm = IsSuperAdmin()
        assert not perm.has_permission(_make_request(user), None)

    def test_anonymous_denied(self):
        from django.contrib.auth.models import AnonymousUser
        perm = IsSuperAdmin()
        assert not perm.has_permission(_make_request(AnonymousUser()), None)


@pytest.mark.django_db
class TestIsParkAdmin:
    @pytest.mark.parametrize("role", ["superadmin", "parkadmin"])
    def test_allowed(self, role):
        user = _auth_user(role)
        perm = IsParkAdmin()
        assert perm.has_permission(_make_request(user), None)

    @pytest.mark.parametrize("role", ["manager", "cashier", "gateoperator", "security", "accountant"])
    def test_denied(self, role):
        user = _auth_user(role)
        perm = IsParkAdmin()
        assert not perm.has_permission(_make_request(user), None)


@pytest.mark.django_db
class TestIsManager:
    @pytest.mark.parametrize("role", ["superadmin", "parkadmin", "manager"])
    def test_allowed(self, role):
        user = _auth_user(role)
        perm = IsManager()
        assert perm.has_permission(_make_request(user), None)

    @pytest.mark.parametrize("role", ["cashier", "gateoperator", "security", "accountant"])
    def test_denied(self, role):
        user = _auth_user(role)
        perm = IsManager()
        assert not perm.has_permission(_make_request(user), None)


@pytest.mark.django_db
class TestIsCashier:
    @pytest.mark.parametrize("role", ["superadmin", "parkadmin", "manager", "cashier"])
    def test_allowed(self, role):
        user = _auth_user(role)
        perm = IsCashier()
        assert perm.has_permission(_make_request(user), None)

    @pytest.mark.parametrize("role", ["gateoperator", "security", "accountant"])
    def test_denied(self, role):
        user = _auth_user(role)
        perm = IsCashier()
        assert not perm.has_permission(_make_request(user), None)


@pytest.mark.django_db
class TestIsGateOperator:
    @pytest.mark.parametrize("role", ["superadmin", "parkadmin", "manager", "cashier", "gateoperator"])
    def test_allowed(self, role):
        user = _auth_user(role)
        perm = IsGateOperator()
        assert perm.has_permission(_make_request(user), None)

    @pytest.mark.parametrize("role", ["security", "accountant"])
    def test_denied(self, role):
        user = _auth_user(role)
        perm = IsGateOperator()
        assert not perm.has_permission(_make_request(user), None)


@pytest.mark.django_db
class TestIsSecurity:
    @pytest.mark.parametrize("role", ["superadmin", "parkadmin", "manager", "cashier", "gateoperator", "security"])
    def test_allowed(self, role):
        user = _auth_user(role)
        perm = IsSecurity()
        assert perm.has_permission(_make_request(user), None)

    def test_accountant_denied(self):
        user = _auth_user("accountant")
        perm = IsSecurity()
        assert not perm.has_permission(_make_request(user), None)
