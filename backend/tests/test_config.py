import pytest
from pydantic import ValidationError

from app.config import Settings


@pytest.mark.parametrize("url", ["hrnzqzuhfzvcfywugbnv", "http://x.supabase.co", "https://nodot"])
def test_bad_supabase_url_gives_clear_error(url):
    with pytest.raises(ValidationError, match="full project URL"):
        Settings(supabase_url=url, _env_file=None)


def test_good_and_empty_supabase_url():
    assert (
        Settings(supabase_url="https://abc.supabase.co/", _env_file=None).supabase_url
        == "https://abc.supabase.co"
    )
    assert Settings(supabase_url="", _env_file=None).supabase_url == ""


def test_sign_in_required_follows_supabase_unless_set(monkeypatch):
    monkeypatch.delenv("AUTH_REQUIRED", raising=False)
    assert Settings(supabase_url="", _env_file=None).sign_in_required is False
    assert Settings(supabase_url="https://abc.supabase.co", _env_file=None).sign_in_required is True
    assert Settings(supabase_url="", auth_required=True, _env_file=None).sign_in_required is True
    assert (
        Settings(supabase_url="https://abc.supabase.co", auth_required=False, _env_file=None).sign_in_required
        is False
    )
