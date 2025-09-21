# OpenTelemetry Blog Series Project

This repository is dedicated to explaining everything about OpenTelemetry, serving as the code and resource companion for a comprehensive blog series on Medium. The goal is to demystify OpenTelemetry, provide practical examples, and help developers implement observability in their applications across different languages and frameworks.

## About This Project

- **Purpose:** To provide hands-on examples, configurations, and explanations for OpenTelemetry concepts, tools, and integrations.
- **Audience:** Developers, DevOps engineers, and anyone interested in observability, tracing, and monitoring modern applications.
- **Content:** Code samples, configuration files, and supporting material referenced in the Medium blog series.

## Blog Series on Medium

Explore the series to learn about telemetry, tracing, and OpenTelemetry:

1. [Telemetry: The Hidden Pulse of Your Applications](https://medium.com/@esteban210301/telemetry-the-hidden-pulse-of-your-applications-de960a72f035)
2. [From Chaos to Clarity: How Tracing Solves Microservice Mayhem](https://medium.com/@esteban210301/from-chaos-to-clarity-how-tracing-solves-microservice-mayhem-3f8f78cd7132)
3. [OpenTelemetry: The Gold Standard for Modern Observability](https://medium.com/@esteban210301/opentelemetry-the-gold-standard-for-modern-observability-4479299c055b)

## Structure

- `Orders/`, `Payments/`, `Products/`: Example microservices in different languages, instrumented with OpenTelemetry.
- `otel-collector-config.yaml`: Example configuration for the OpenTelemetry Collector.
- `compose.yml`: Docker Compose setup for running the full stack locally.

## Getting Started


1. Clone the repository.
2. Make sure you have [Docker](https://www.docker.com/products/docker-desktop/) and [Podman Compose](https://podman.io/docs/installation) (or Docker Compose) installed.
3. In the project root, run the following command to start all services:

	```powershell
	podman compose up -d
	# or, if using Docker Compose:
	docker compose up -d
	```

4. Wait for all services to become healthy. You can check container status with:

	```powershell
	podman ps
	# or
	docker ps
	```

5. Access the sample applications and dashboards:
	- **Orders API:** http://localhost:5000
	- **Payments API:** http://localhost:8000
	- **Products API:** http://localhost:8080
	- **Aspire Dashboard:** [http://localhost:18888](http://localhost:18888)
	  - The Aspire dashboard provides a .NET-centric view of distributed traces, metrics, and logs. No authentication is required by default.
	- **Jaeger UI:** [http://localhost:16686](http://localhost:16686)
	  - Jaeger is a popular open-source tracing UI. Use it to visualize and search traces collected from all instrumented services.

6. To stop all services:

	```powershell
	podman compose down
	# or
	docker compose down
	```


## Contributing

Contributions, suggestions, and questions are welcome! Feel free to open issues or submit pull requests.

---

For more details, check out the blog series and explore the code examples in this repository.
