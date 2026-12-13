"""Sending email (WBS-2.2, ADR 0014). No mail server is used: SMTP is a fake object."""

import logging
import smtplib
import ssl
from typing import Any

import pytest
from pydantic import ValidationError

from app import mail
from app.config import Settings, settings

# Bound before the autouse outbox fixture replaces mail.deliver for every test.
from app.mail import deliver

ADDRESS = "oyuncu@example.com"
EMAIL = mail.verification_email(ADDRESS, "oyuncu", "abc.def-ghi_jkl")


class FakeSMTP:
    """Records what the backend does with an SMTP connection."""

    instances: list["FakeSMTP"] = []
    fail_with: Exception | None = None
    implicit_tls = False

    def __init__(
        self, host: str, port: int, timeout: float, context: ssl.SSLContext | None = None
    ) -> None:
        self.address, self.timeout, self.context = (host, port), timeout, context
        self.calls: list[str] = []
        self.sent: list[Any] = []
        FakeSMTP.instances.append(self)

    def __enter__(self) -> "FakeSMTP":
        return self

    def __exit__(self, *exc: object) -> None:
        self.calls.append("quit")

    def starttls(self, context: ssl.SSLContext | None = None) -> None:
        self.calls.append("starttls")
        self.context = context

    def login(self, username: str, password: str) -> None:
        self.calls.append(f"login {username}")

    def send_message(self, message: Any) -> None:
        if FakeSMTP.fail_with:
            raise FakeSMTP.fail_with
        self.sent.append(message)


class FakeSMTPSSL(FakeSMTP):
    implicit_tls = True


@pytest.fixture
def smtp(monkeypatch: pytest.MonkeyPatch) -> type[FakeSMTP]:
    FakeSMTP.instances, FakeSMTP.fail_with = [], None
    monkeypatch.setattr(smtplib, "SMTP", FakeSMTP)
    monkeypatch.setattr(smtplib, "SMTP_SSL", FakeSMTPSSL)
    for name, value in {
        "mail_backend": "smtp",
        "smtp_host": "smtp.example.com",
        "smtp_port": 587,
        "smtp_security": "starttls",
        "smtp_username": "kullanici",
        "smtp_password": "sifre",
        "mail_from": "Kürsü <kursu@example.com>",
    }.items():
        monkeypatch.setattr(settings, name, value)
    return FakeSMTP


def verifies_the_server(context: ssl.SSLContext | None) -> bool:
    return (
        context is not None and context.verify_mode == ssl.CERT_REQUIRED and context.check_hostname
    )


def test_the_verification_email_carries_the_link_in_both_parts() -> None:
    link = f"{settings.frontend_base_url.rstrip('/')}/verify-email?token=abc.def-ghi_jkl"

    assert link in EMAIL.text
    assert f'href="{link}"' in EMAIL.html
    assert EMAIL.subject == "Kürsü hesabınızı doğrulayın"


def test_the_console_backend_logs_the_email_and_sends_nothing(
    monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    monkeypatch.setattr(settings, "mail_backend", "console")
    monkeypatch.setattr(smtplib, "SMTP", None)  # any use would fail

    with caplog.at_level(logging.INFO, logger="app.mail"):
        deliver(EMAIL)

    assert "/verify-email?token=abc.def-ghi_jkl" in caplog.text


def test_smtp_sends_text_and_html_after_starttls_and_login(
    smtp: type[FakeSMTP], caplog: pytest.LogCaptureFixture
) -> None:
    with caplog.at_level(logging.INFO, logger="app.mail"):
        deliver(EMAIL)

    [server] = smtp.instances
    assert not server.implicit_tls
    assert server.address == ("smtp.example.com", 587)
    assert server.calls == ["starttls", "login kullanici", "quit"]
    assert verifies_the_server(server.context)
    [message] = server.sent
    assert message["To"] == ADDRESS
    assert message["From"] == "Kürsü <kursu@example.com>"
    assert message.get_body(("plain",)).get_content() == EMAIL.text
    assert message.get_body(("html",)).get_content().strip() == EMAIL.html
    assert "sent" in caplog.text
    assert ADDRESS not in caplog.text


def test_smtp_over_ssl_verifies_the_server_from_the_start(
    smtp: type[FakeSMTP], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(settings, "smtp_security", "ssl")

    deliver(EMAIL)

    [server] = smtp.instances
    assert server.implicit_tls
    assert server.calls == ["login kullanici", "quit"]
    assert verifies_the_server(server.context)


def test_smtp_without_security_sends_without_login(
    smtp: type[FakeSMTP], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(settings, "smtp_security", "none")
    monkeypatch.setattr(settings, "smtp_username", "")

    deliver(EMAIL)

    [server] = smtp.instances
    assert not server.implicit_tls
    assert server.calls == ["quit"]
    assert len(server.sent) == 1


@pytest.mark.parametrize(
    "error",
    [
        smtplib.SMTPAuthenticationError(535, b"bad credentials"),
        smtplib.SMTPRecipientsRefused({ADDRESS: (550, b"no such user")}),
        smtplib.SMTPDataError(550, f"<{ADDRESS}>: Recipient address rejected".encode()),
        UnicodeEncodeError("ascii", "ş", 0, 1, "not ascii"),
    ],
    ids=lambda error: type(error).__name__,
)
def test_a_failed_send_is_logged_without_the_address_or_link(
    smtp: type[FakeSMTP], caplog: pytest.LogCaptureFixture, error: Exception
) -> None:
    smtp.fail_with = error

    with caplog.at_level(logging.ERROR, logger="app.mail"):
        deliver(EMAIL)  # does not raise

    assert "could not be sent" in caplog.text
    assert type(error).__name__ in caplog.text
    assert ADDRESS not in caplog.text
    assert "token=" not in caplog.text


@pytest.mark.parametrize(
    ("values", "problem"),
    [
        ({"mail_backend": "smtp", "mail_from": "a@example.com"}, "SMTP_HOST and MAIL_FROM"),
        ({"mail_backend": "smtp", "smtp_host": "smtp.example.com"}, "SMTP_HOST and MAIL_FROM"),
        (
            {
                "mail_backend": "smtp",
                "smtp_host": "smtp.example.com",
                "mail_from": "a@example.com",
                "smtp_security": "none",
                "smtp_username": "kullanici",
            },
            "unencrypted",
        ),
        (
            {"app_env": "staging", "jwt_secret": "x" * 40, "mail_backend": "console"},
            "must be smtp",
        ),
        ({"email_verification_expire_hours": 0}, "greater than 0"),
    ],
    ids=["no-host", "no-sender", "password-in-clear", "console-outside-development", "no-expiry"],
)
def test_unsafe_mail_settings_stop_the_app(values: dict[str, Any], problem: str) -> None:
    with pytest.raises(ValidationError, match=problem):
        Settings(_env_file=None, **values)


def test_a_complete_smtp_setup_is_accepted_outside_development() -> None:
    Settings(
        _env_file=None,
        app_env="staging",
        jwt_secret="x" * 40,
        mail_backend="smtp",
        smtp_host="smtp.example.com",
        mail_from="a@example.com",
        smtp_username="kullanici",
    )
