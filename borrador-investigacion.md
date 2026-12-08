# Tarea 2 · Correo electrónico y Cloud Run

Bazán Silva Miguel Alberto · Administración de Servicios de Internet · Grupo 3 · Semestre 2027-1

## 1. ESMTP, S/MIME y SASL

**ESMTP** amplía SMTP. Al recibir `EHLO`, el servidor anuncia las extensiones que admite. Por ejemplo, `SIZE` permite conocer el tamaño máximo de mensaje, `STARTTLS` permite negociar TLS y `AUTH` permite autenticar al cliente. Se utiliza el puerto TCP 25 para transporte entre servidores y el 587 para el envío desde clientes, normalmente con STARTTLS. El 465 se usa para ese envío con TLS implícito. La ventaja es que cada cliente puede usar las capacidades compatibles. Si el servidor carece de una extensión, la función correspondiente queda limitada. [SMTP, RFC 5321](https://www.rfc-editor.org/info/rfc5321/) · [Envío, RFC 6409](https://www.rfc-editor.org/info/rfc6409/) · [TLS, RFC 8314](https://www.rfc-editor.org/info/rfc8314/)

**S/MIME** agrega protección criptográfica al contenido MIME. La firma permite verificar quién firmó y si el contenido firmado cambió. El cifrado usa la clave pública del destinatario y protege el contenido hasta que se usa la clave privada correspondiente. Se transporta como parte del mensaje por los protocolos de correo habituales. S/MIME opera sobre el mensaje y carece de un puerto propio. Su ventaja es mantener la protección del contenido durante el almacenamiento y reenvío. Su costo de operación está en gestionar certificados y claves y conseguir el certificado correcto de cada destinatario. [S/MIME, RFC 8551](https://www.rfc-editor.org/info/rfc8551/)

**SASL** es un marco para integrar distintos mecanismos de autenticación en protocolos de aplicación. En SMTP, la extensión `AUTH` permite negociar el mecanismo. En IMAP se usa `AUTHENTICATE`. La autenticación ocurre en el puerto del protocolo que la usa, por ejemplo SMTP sobre 587 o 465 e IMAP sobre 993. Su ventaja es que se pueden cambiar o ampliar los mecanismos sin rediseñar el protocolo. Ambos extremos deben aceptar un mecanismo común. Si se usa `PLAIN`, TLS protege las credenciales durante el tránsito. [SASL, RFC 4422](https://www.rfc-editor.org/info/rfc4422/) · [SMTP AUTH, RFC 4954](https://www.rfc-editor.org/info/rfc4954/)

## 2. Seguridad de POP e IMAP

Se recomienda TLS implícito, con POP3S en TCP 995 e IMAPS en TCP 993. En instalaciones que usan los puertos 110 de POP3 y 143 de IMAP, el servidor puede exigir la negociación de TLS con `STLS` o `STARTTLS`, respectivamente, antes de autenticar. El cliente debe validar el certificado y su nombre de servidor. Además, OAuth 2.0 o la autenticación multifactor del proveedor reducen el riesgo de usar contraseñas reutilizadas cuando el servicio y el cliente los admiten. TLS protege el intercambio entre el cliente y el servidor. [TLS para acceso a correo, RFC 8314](https://www.rfc-editor.org/info/rfc8314/)

## 3. Almacenamiento de un servidor de correo

La cola SMTP conserva mensajes pendientes de entrega. Cuando el servidor realiza la entrega local, el mensaje se guarda en el buzón del destinatario junto con sus encabezados, cuerpo y adjuntos. En **mbox** varios mensajes de un buzón se guardan en un archivo. En **Maildir** cada mensaje ocupa un archivo y los directorios `tmp`, `new` y `cur` distinguen estados de almacenamiento. Otros servicios usan almacenes propios con índices para búsqueda y metadatos como el estado de lectura. En la práctica 3, Sendmail hizo la entrega local, el mensaje apareció en el mbox y Dovecot lo sirvió por IMAPS. [Formatos de buzón de Dovecot](https://doc.dovecot.org/2.4.1/core/config/mailbox_formats/overview.html) · [IMAP, RFC 9051](https://www.rfc-editor.org/rfc/rfc9051.html)

## 4. Webmail

El correo web permite leer, escribir y organizar mensajes desde un navegador. El navegador se conecta por HTTPS a una aplicación web. Después de autenticar al usuario, la aplicación consulta el buzón con IMAP o con la interfaz del proveedor y, cuando se envía un mensaje, lo entrega al servicio de correo por SMTP o mediante la interfaz correspondiente. Roundcube es un ejemplo de cliente web basado en IMAP. En la práctica 3, WebMail de Axigen permitió consultar y enviar mensajes desde el navegador. [Roundcube](https://roundcube.net/) · [IMAP, RFC 9051](https://www.rfc-editor.org/rfc/rfc9051.html)

## 5. Fraude BEC y detección con IA

En un fraude BEC alguien se hace pasar por un directivo, proveedor u otro contacto de confianza. Puede usar una cuenta comprometida para pedir, por ejemplo, un cambio de cuenta bancaria en una factura. Al recibir el correo, un filtro con aprendizaje automático puede comparar el remitente y el dominio con el historial de contactos y combinar eso con señales como una petición de pago inusual o un enlace sospechoso. El sistema puede advertir al usuario o poner el mensaje en cuarentena para revisión. Como puede equivocarse y una cuenta auténtica también puede estar comprometida, conviene verificar los cambios de pago por un canal conocido e independiente. [FBI · Business Email Compromise](https://www.fbi.gov/how-we-can-help-you/common-frauds-and-scams/business-email-compromise) · [Microsoft Defender · Políticas contra phishing](https://learn.microsoft.com/en-us/defender-office-365/anti-phishing-policies-about)

## 6. Programa SMTP

El programa lee `SMTP_FROM`, `SMTP_TO` y `SMTP_APP_PASSWORD` del archivo local `.env`. A partir de la plantilla HTML construye un mensaje MIME con alternativas de texto plano y HTML. Abre una conexión TLS a Gmail en `smtp.gmail.com:465`, se autentica y entrega el mensaje mediante SMTP. Gmail informa si acepta el mensaje. La evidencia de la prueba debe mostrar la ejecución y el correo en la carpeta Enviados. [Programa](src/enviar_correo.py) · [Plantilla HTML](src/cuerpo-correo.html) · [Google · Contraseñas de aplicación](https://support.google.com/accounts/answer/185833?hl=es)
