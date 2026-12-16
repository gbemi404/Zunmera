# WhatsApp configuration validation example

This folder contains a small, isolated Zunmera code sample for validating
WhatsApp Cloud API deployment configuration before a webhook or outbound
messaging feature is enabled.

## What it demonstrates

- Required configuration is supplied through environment variables.
- Callback URLs must use public HTTPS and the expected webhook path.
- Required account identifiers are checked without printing their values.
- Webhook and outbound messaging each require explicit enablement.
- Validation errors identify missing configuration names, not secret values.

## What it does not do

This sample does not contact Meta, send messages, receive webhooks, access a
database, or prove that a production WhatsApp integration is active. It is
only the configuration-validation boundary.

The test values are synthetic placeholders. Replace them only in a local
environment with values from your own secure secret manager; never commit
real credentials.

## Run the tests

From this folder, with Python 3.10 or later:

```powershell
python -m unittest -v test_zunmera_whatsapp_config.py
```

The example uses only Python's standard library.
