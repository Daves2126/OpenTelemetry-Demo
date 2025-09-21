# OpenTelemetry auto-instrumentation setup for Payments

1. Install dependencies (add to pyproject.toml):
   - opentelemetry-distro
   - opentelemetry-exporter-otlp

2. Set environment variables (example):
   - OTEL_SERVICE_NAME=payments
   - OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317
   - OTEL_TRACES_EXPORTER=otlp

3. Run your app with auto-instrumentation:
   opentelemetry-instrument python main.py

You can add more exporters or configuration as needed. See https://opentelemetry.io/docs/instrumentation/python/ for details.
