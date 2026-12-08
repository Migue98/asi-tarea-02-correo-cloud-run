"""Envía un mensaje de texto y HTML mediante SMTP de Gmail."""

from configparser import ConfigParser, Error as ConfigError
from email.errors import HeaderParseError
from email.headerregistry import Address
from email.message import EmailMessage
from email.utils import formatdate, make_msgid
from html import unescape
from pathlib import Path
import re
import smtplib
import ssl
import sys


SRC_DIR = Path(__file__).resolve().parent
ASUNTO = "Tarea 2 de ASI · Prueba de envío SMTP"


def cargar_configuracion():
    path = SRC_DIR.parent / ".env"
    config = ConfigParser(interpolation=None)
    try:
        config.read_string("[smtp]\n" + path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        raise SystemExit("Copia .env.example a .env y completa sus campos.") from None
    except (ConfigError, OSError, UnicodeError):
        raise SystemExit("Revisa el formato CLAVE=valor del archivo .env.") from None
    settings = config["smtp"]
    remitente = settings.get("SMTP_FROM", "").strip()
    destinatario = settings.get("SMTP_TO", "").strip()
    clave = "".join(settings.get("SMTP_APP_PASSWORD", "").split())
    if not (remitente and destinatario and clave):
        raise SystemExit("Completa SMTP_FROM, SMTP_TO y SMTP_APP_PASSWORD en .env.")

    try:
        origen = Address(addr_spec=remitente)
        destino = Address(addr_spec=destinatario)
    except (HeaderParseError, ValueError):
        raise SystemExit("Revisa las direcciones SMTP_FROM y SMTP_TO en .env.") from None
    if not (origen.domain and destino.domain):
        raise SystemExit("Usa direcciones completas, con usuario y dominio.")
    return origen, destino, clave


def crear_mensaje(remitente, destinatario):
    try:
        plantilla = (SRC_DIR / "cuerpo-correo.html").read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        raise SystemExit("No se pudo abrir cuerpo-correo.html.") from None
    _, inicio, resto = plantilla.partition("<!-- Inicio del cuerpo -->")
    cuerpo_html, fin, _ = resto.partition("<!-- Fin del cuerpo -->")
    if not (inicio and fin):
        raise SystemExit("Conserva los comentarios de inicio y fin del cuerpo en el HTML.")
    texto = re.sub(r"<br\s*/?>|</p\s*>", "\n", cuerpo_html, flags=re.IGNORECASE)
    texto = unescape(re.sub(r"<[^>]*>", "", texto))
    texto_plano = "\n".join(linea.strip() for linea in texto.strip().splitlines())

    mensaje = EmailMessage()
    mensaje["From"] = remitente
    mensaje["To"] = destinatario
    mensaje["Subject"] = ASUNTO
    mensaje["Date"] = formatdate(localtime=True)
    mensaje["Message-ID"] = make_msgid(domain=remitente.domain)
    mensaje.set_content(texto_plano)
    mensaje.add_alternative(plantilla, subtype="html")
    return mensaje


def main():
    remitente, destinatario, clave = cargar_configuracion()
    mensaje = crear_mensaje(remitente, destinatario)
    try:
        with smtplib.SMTP_SSL(
            "smtp.gmail.com", 465, timeout=20, context=ssl.create_default_context()
        ) as smtp:
            smtp.login(remitente.addr_spec, clave)
            smtp.send_message(mensaje)
    except smtplib.SMTPAuthenticationError:
        raise SystemExit(
            "Gmail rechazó la autenticación. Revisa la cuenta y la clave de aplicación."
        ) from None
    except (smtplib.SMTPException, OSError) as error:
        raise SystemExit(f"La sesión SMTP falló ({type(error).__name__}).") from None
    print(f"Gmail aceptó el mensaje para {destinatario.addr_spec}.")


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("Ejecuta el programa sin argumentos. Edita las direcciones en .env.")
    main()
