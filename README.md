# Tarea 2 · Correo electrónico y Cloud Run

Bazán Silva Miguel Alberto · Administración de Servicios de Internet · Grupo 3 · Semestre 2027-1

- [Reporte en PDF](tarea-02-correo-cloud-run.pdf)
- [Respuestas de investigación](borrador-investigacion.md)
- [Evidencias A1–A5 de Cloud Run](evidencias/)

## Prueba de envío por SMTP

El [programa en Python](src/enviar_correo.py) usa SMTP con TLS para enviar el mensaje mediante Gmail. El cuerpo se edita en la [plantilla HTML](src/cuerpo-correo.html). [Fragmentos comentados del programa](evidencias/smtp-codigo-comentado.png)

Gmail aceptó el correo de prueba al profesor y el mensaje quedó en **Enviados** con el botón y el enlace al repositorio. [Captura de la terminal](evidencias/smtp-envio-aceptado-gmail.png) · [Correo en Enviados](evidencias/smtp-correo-html-enviados.png)

1. Desde esta carpeta, usa este comando para crear tu copia de [`.env.example`](.env.example) si hace falta.

   ```powershell
   if (-not (Test-Path -LiteralPath '.env')) {
       Copy-Item -LiteralPath '.env.example' -Destination '.env'
   }
   ```

2. Completa `SMTP_FROM` con tu Gmail y `SMTP_APP_PASSWORD` con la contraseña de aplicación de esa cuenta. `SMTP_TO` contiene el correo del profesor. Git ignora el archivo local `.env`. [Ayuda de Google](https://support.google.com/accounts/answer/185833?hl=es)
3. Ejecuta el programa desde la misma carpeta.

   ```powershell
   python .\src\enviar_correo.py
   ```

4. Guarda una captura de la terminal que muestre `Gmail aceptó el mensaje` y otra del correo en **Enviados**.
