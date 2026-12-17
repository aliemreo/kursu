"""Sending email: the verification link after registration (WBS-2.2, ADR 0014) and the
password reset link (ADR 0019).

Emails are sent after the response, so a slow or failing mail server never holds up or fails a
request. A failure is logged, and the player can ask for another email.
"""

import html
import logging
import smtplib
import ssl
from dataclasses import dataclass
from email.message import EmailMessage
from urllib.parse import urlencode

from app.config import settings

logger = logging.getLogger(__name__)

SMTP_TIMEOUT_SECONDS = 15


@dataclass(frozen=True)
class Email:
    to: str
    subject: str
    text: str
    html: str


def verification_link(token: str) -> str:
    return f"{settings.frontend_base_url.rstrip('/')}/verify-email?{urlencode({'token': token})}"


def verification_email(to: str, username: str, token: str) -> Email:
    link = verification_link(token)
    hours = settings.email_verification_expire_hours
    text = (
        f"Merhaba {username},\n\n"
        "Kürsü hesabınızı etkinleştirmek için bu bağlantıyı açın:\n"
        f"{link}\n\n"
        f"Bağlantı {hours} saat geçerlidir. Bu hesabı siz açmadıysanız bu e-postayı "
        "yok sayabilirsiniz.\n"
    )
    body = (
        f"<p>Merhaba {html.escape(username)},</p>"
        "<p>Kürsü hesabınızı etkinleştirmek için bu bağlantıyı açın:</p>"
        f'<p><a href="{html.escape(link)}">Hesabımı doğrula</a></p>'
        f"<p>Bağlantı {hours} saat geçerlidir. Bu hesabı siz açmadıysanız bu e-postayı "
        "yok sayabilirsiniz.</p>"
    )
    return Email(to=to, subject="Kürsü hesabınızı doğrulayın", text=text, html=body)


def reset_link(token: str) -> str:
    return f"{settings.frontend_base_url.rstrip('/')}/reset-password?{urlencode({'token': token})}"


def password_reset_email(to: str, username: str, token: str) -> Email:
    link = reset_link(token)
    minutes = settings.password_reset_expire_minutes
    text = (
        f"Merhaba {username},\n\n"
        "Kürsü şifrenizi yenilemek için bu bağlantıyı açın:\n"
        f"{link}\n\n"
        f"Bağlantı {minutes} dakika geçerlidir ve bir kez kullanılabilir. Şifre yenilemeyi siz "
        "istemediyseniz bu e-postayı yok sayabilirsiniz; şifreniz değişmez.\n"
    )
    body = (
        f"<p>Merhaba {html.escape(username)},</p>"
        "<p>Kürsü şifrenizi yenilemek için bu bağlantıyı açın:</p>"
        f'<p><a href="{html.escape(link)}">Yeni şifre belirle</a></p>'
        f"<p>Bağlantı {minutes} dakika geçerlidir ve bir kez kullanılabilir. Şifre yenilemeyi "
        "siz istemediyseniz bu e-postayı yok sayabilirsiniz; şifreniz değişmez.</p>"
    )
    return Email(to=to, subject="Kürsü şifrenizi yenileyin", text=text, html=body)


def deliver(email: Email) -> None:
    """Send an email with the configured backend; failures are logged, never raised."""
    try:
        if settings.mail_backend == "smtp":
            _send_smtp(email)
            # Without the address or the link, like the failure below.
            logger.info("Email %r sent", email.subject)
        else:
            # Development only: the link is in the log, so it can be opened from there.
            logger.info("Email (not sent, MAIL_BACKEND=console): %s\n%s", email.subject, email.text)
    except Exception as exc:  # a background task has no caller to raise to
        # Only the kind of error and the SMTP code: an error's text can name the recipient
        # (a refused address), and the address and the link stay out of the log.
        code = getattr(exc, "smtp_code", None)
        logger.error(
            "Email %r could not be sent: %s%s",
            email.subject,
            type(exc).__name__,
            f" (SMTP {code})" if code else "",
        )


def _send_smtp(email: Email) -> None:
    message = EmailMessage()
    message["Subject"] = email.subject
    message["From"] = settings.mail_from
    message["To"] = email.to
    message.set_content(email.text)
    message.add_alternative(email.html, subtype="html")

    # Checks the server's certificate and host name. Without a context smtplib accepts any
    # certificate, and whoever sits in between would read SMTP_PASSWORD and every link.
    context = ssl.create_default_context()
    if settings.smtp_security == "ssl":
        server = smtplib.SMTP_SSL(
            settings.smtp_host, settings.smtp_port, timeout=SMTP_TIMEOUT_SECONDS, context=context
        )
    else:
        server = smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=SMTP_TIMEOUT_SECONDS)
    with server:
        if settings.smtp_security == "starttls":
            server.starttls(context=context)
        if settings.smtp_username:
            server.login(settings.smtp_username, settings.smtp_password)
        server.send_message(message)
