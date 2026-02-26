# Automatización – Envío de Contratos por Gmail

Solución en **Python** para el **envío automatizado y auditable de contratos personalizados por correo electrónico**, utilizando **Gmail API con OAuth 2.0**, validación previa de datos y archivos, y generación de logs para control y auditoría.

El sistema está diseñado para **uso institucional**, sin uso de contraseñas, sin SMTP básico y con control estricto de errores.

---

## 🚀 Funcionalidades principales

- 📄 Lectura de datos desde archivo CSV
- 📎 Búsqueda automática del contrato correspondiente
- ✉️ Envío de correos personalizados vía Gmail API
- 🔐 Autenticación segura OAuth 2.0 (sin contraseñas)
- 🧪 Modo de validación previa (no envía correos)
- 🧾 Modo simulación (DRY_RUN)
- 🟢 Modo producción (envío real)
- 🗑️ Limpieza automática del correo enviado (mover a Papelera)
- 📊 Logs de envío y logs de validación para auditoría

---

## 🗂️ Estructura del proyecto

```text
envio_contratos_gmail/
├── main.py
├── src/
│   ├── gmail_auth.py
│   ├── mail_sender.py
│   ├── contract_resolver.py
│   ├── validators.py
│   ├── logger.py
│   ├── cleaner.py
│   └── path_utils.py
├── config/
│   └── config.yaml
├── data/
│   └── personas_3.csv          (no se versiona con datos reales)
├── contratos/
│   └── *.pdf                   (no se versiona)
├── auth/
│   └── credentials.json        (no se versiona)
├── requirements.txt
└── README.md
