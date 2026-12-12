import pytest
from fastapi import HTTPException
from fastapi.security import HTTPBasicCredentials

from app.dependencies import require_basic_auth


class TestRequireBasicAuth:
    def test_valid_basic_auth(self):
        credentials = HTTPBasicCredentials(username="hello", password="world")
        result = require_basic_auth(credentials)
        assert result is None

    def test_invalid_basic_auth(self):
        credentials = HTTPBasicCredentials(username="oops", password="I, did it again")

        with pytest.raises(HTTPException) as exc:
            require_basic_auth(credentials)

        assert exc.value.status_code == 401
        assert exc.value.detail == "Invalid credentials"
        assert exc.value.headers == {"WWW-Authenticate": "Basic"}

    @pytest.mark.parametrize("field", ["basic_auth_username", "basic_auth_password"])
    def test_rejects_all_when_credentials_not_configured(self, monkeypatch, _settings, field):
        monkeypatch.setattr(_settings, field, "")
        credentials = HTTPBasicCredentials(
            username=_settings.basic_auth_username,
            password=_settings.basic_auth_password,
        )

        with pytest.raises(HTTPException) as exc:
            require_basic_auth(credentials)

        assert exc.value.status_code == 503
        assert exc.value.detail == "Auth not configured"
