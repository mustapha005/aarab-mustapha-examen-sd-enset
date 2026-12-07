# Agentic Banking

[![Build, test and package](https://github.com/mustapha005/aarab-mustapha-examen-sd-enset/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/mustapha005/aarab-mustapha-examen-sd-enset/actions/workflows/ci.yml)
![Java 17](https://img.shields.io/badge/Java-17-ED8B00?logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-3.4.13-6DB33F?logo=springboot&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=20232A)
![Docker Compose](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)

**A distributed banking prototype demonstrating microservices, CQRS, Event Sourcing, and an AI assistant powered by Google Gemini.**

Developed by **Mustapha Aarab**  
**Master SDIA — ENSET, Université Hassan II de Casablanca**  
Examen : *Systèmes Distribués Agentiques* · Pr. Mohamed Youssfi

---

## Overview

**Agentic Banking** is an academic proof of concept for a modular banking application. It provides beneficiary management, bank-transfer processing, a web dashboard, and a conversational assistant that can retrieve banking information through the Model Context Protocol (MCP).

The backend is split into Spring Boot microservices. Axon Framework handles commands and events, while dedicated H2 read models serve queries. Spring Cloud provides service discovery, centralized configuration, and API routing. The React frontend communicates with backend services through a reactive API Gateway.

The assistant uses Google Gemini through Spring AI. It accesses banking data through six explicitly allowlisted, read-only MCP tools; it cannot create or change beneficiaries or transfers.

> **Scope:** This is an educational prototype, not a production banking platform. Balances are simulated, the demo view is shared, and production authentication and authorization controls are proposed but not enabled. See [Security and limitations](#security-and-limitations).

## Application preview

<p align="center">
  <img src="docs/screenshots/dashboard.png" alt="Atlas Bank dashboard" width="92%">
</p>
<p align="center">
  <em>Atlas Bank — dashboard with demonstration banking data.</em>
</p>

<p align="center">
  <img src="docs/screenshots/beneficiaries.png" alt="Beneficiary management" width="48%">
  <img src="docs/screenshots/transfers.png" alt="Transfer management" width="48%">
</p>
<p align="center">
  <img src="docs/screenshots/assistant.png" alt="Gemini banking assistant" width="92%">
</p>

## Features

### Beneficiary management
- Create and list physical or legal beneficiaries.
- Validate Moroccan RIBs: 24 digits, including the check key.
- Prevent duplicate beneficiary records.
- Filter beneficiaries by person type.

### Transfer management
- Create transfers for an existing beneficiary.
- Validate required fields, amount precision, and simulated source-account balance.
- Filter transfers by status and beneficiary.
- Execute, reject, or cancel a pending transfer.
- Enforce terminal-state rules: a transfer can transition only from **PENDING**.

### AI banking assistant
- Ask questions about beneficiaries and transfers in French.
- Retrieve current data through MCP tools exposed by the business services.
- Keep bounded conversation history per session and allow sessions to be cleared.
- Report which MCP tools were actually called.
- Restrict the assistant to read-only operations; write requests must be completed through the web application.

### Distributed-systems and delivery concerns
- CQRS and Event Sourcing with Axon Framework and Axon Server.
- Independent business services with separate H2 read models.
- Service discovery with Eureka and centralized configuration with Spring Cloud Config.
- Reactive API Gateway with service-aware routing and CORS configuration.
- Docker Compose orchestration, health checks, and persistent Axon event-store volumes.
- GitHub Actions pipeline for backend tests, frontend build, and container builds.

## Architecture

![Agentic Banking architecture](docs/diagrams/architecture.svg)

### Request and data flow

1. The React application sends API requests to the Spring Cloud Gateway.
2. The Gateway routes requests to the beneficiary, transfer, or chatbot service.
3. A business service validates a command in its Axon aggregate and publishes the resulting event to Axon Server.
4. Event handlers update that service's H2 read model. Queries are served from the read model through Axon's Query Gateway.
5. The chatbot connects to the two business services over MCP (HTTP/SSE). Gemini can invoke only the registered read-only tools and uses their results to formulate an answer.

**Important:** command acceptance and query visibility are asynchronous. A successful command normally returns HTTP **202 Accepted**; the corresponding read model may take a short time to reflect the event. The frontend polls for the projection before showing the updated record.

### Services and ports

| Component | Responsibility | Port |
|---|---|---:|
| **frontend** | React, TypeScript, Vite; Nginx serves the production build | **3000** (dev: **5173**) |
| **gateway-service** | Reactive API Gateway, routing, and CORS | **8888** |
| **beneficiary-service** | Beneficiary commands, events, queries, H2 projection, MCP server | **8081** |
| **transfer-service** | Transfer commands, events, queries, H2 projection, MCP server | **8082** |
| **chat-bot-service** | Gemini integration, MCP client, and conversation sessions | **8083** |
| **discovery-service** | Eureka service registry | **8761** |
| **config-service** | Spring Cloud Config using the native config-repo directory | **9999** |
| **Axon Server** | Command/event infrastructure and event store | **8024 / 8124** |
| **banking-api** | Shared Java contracts, query messages, views, and enums | Library |

The Docker Compose stack publishes its host ports on loopback (**127.0.0.1**). Internal service-to-service communication uses the Compose network.

### CQRS and Event Sourcing

The two business services separate the write and read sides:

- **Command side:** Axon aggregates enforce domain rules and emit events.
- **Event store:** Axon Server stores the event streams.
- **Query side:** event handlers update a service-specific H2 projection.
- **Read API:** Query Gateway handlers return the projected views.

The services do not share business tables. The transfer service checks that a beneficiary exists through an Axon query before accepting a transfer command.

### MCP tools available to Gemini

| Business service | Read-only tools |
|---|---|
| Beneficiaries | **listBeneficiaries**, **getBeneficiaryById** |
| Transfers | **listTransfers**, **getTransfersByStatus**, **getTransfersByBeneficiary**, **getTransferById** |

The chatbot applies an explicit tool allowlist. No MCP write operation is registered for the assistant.

## Technology stack

| Area | Technologies |
|---|---|
| Language and runtime | Java 17 |
| Backend | Spring Boot 3.4.13, Maven |
| Microservices infrastructure | Spring Cloud 2024.0.3, Eureka, Config Server, Gateway |
| Distributed domain model | Axon Framework 4.10.3, CQRS, Event Sourcing |
| Read models | H2, Spring Data JPA |
| AI integration | Google Gemini, Spring AI |
| Agent/tool integration | Model Context Protocol (MCP), HTTP/SSE |
| Frontend | React 19, TypeScript 5.8, Vite 6 |
| Web server | Nginx |
| Packaging and orchestration | Docker, Docker Compose |
| Automation | GitHub Actions |

The chatbot uses Spring AI's Google GenAI integration. The Gemini model is configurable through **GEMINI_MODEL**; the default in **.env.example** is **gemini-3.5-flash-lite**.

## Getting started

### Prerequisites

For the Docker Compose setup:

- Git
- Docker Engine or Docker Desktop with the Docker Compose v2 plugin
- Python 3 (for the optional demo-data and smoke-test scripts)
- A Google Gemini API key (only required for live assistant conversations)

### 1. Clone the repository

~~~bash
git clone https://github.com/mustapha005/aarab-mustapha-examen-sd-enset.git
cd aarab-mustapha-examen-sd-enset
~~~

### 2. Configure environment variables

Create a local environment file from the example:

~~~bash
cp .env.example .env
~~~

Open **.env** and set your Gemini API key:

~~~dotenv
GEMINI_API_KEY=your_google_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
AXON_ACCESS_TOKEN=
~~~

Keep the real **.env** file private. It is ignored by Git; never commit API keys or other secrets. **GEMINI_API_KEY** is read by the backend, not by the React application.

The banking services and frontend can start without a configured Gemini key. Live assistant requests will remain unavailable until a valid key is supplied.

### 3. Build and start the application

From the repository root:

~~~bash
docker compose up -d --build --wait --wait-timeout 300
~~~

### 4. (Optional) Load demonstration data

~~~bash
python scripts/seed_demo.py
~~~

The seed script creates clearly labelled **DEMO** beneficiaries and transfers through the application API. It can be rerun without recreating the same demo records.

### 5. (Optional) Run runtime checks

Run HTTP and MCP checks:

~~~bash
python scripts/smoke.py
~~~

To include a live Gemini conversation and assistant-tool checks, use:

~~~bash
python scripts/smoke.py --chat
~~~

The **--chat** option requires a valid server-side **GEMINI_API_KEY** and makes real requests to the configured model provider.

### 6. Open the application

| Interface | URL |
|---|---|
| Atlas Bank frontend | http://localhost:3000 |
| API Gateway | http://localhost:8888 |
| Eureka dashboard | http://localhost:8761 |
| Config Server | http://localhost:9999 |
| Axon Server UI | http://localhost:8024 |

Useful Docker commands:

~~~bash
# List services and health status
docker compose ps

# Follow Gateway logs
docker compose logs -f gateway-service

# Stop the stack (keeps named volumes)
docker compose down
~~~

**docker compose down -v** also deletes the named Axon volumes and their persisted event history. Use it only when you intentionally want to reset that data.

## Local development on Windows

The repository also includes scripts to run the Java services and Vite frontend locally, while Axon Server runs in Docker.

**Requirements:** PowerShell 7 (**pwsh**), Java 17, Maven, Node.js 22+, npm, Docker, and Python 3 for the optional seed and smoke scripts.

~~~powershell
# Create .env first, if needed, and configure GEMINI_API_KEY.
pwsh -File scripts/Start-Local.ps1

# Optional: load demo data and run checks.
python scripts/seed_demo.py
python scripts/smoke.py --chat

# Stop the local Java and frontend processes.
pwsh -File scripts/Stop-Local.ps1
~~~

The local Vite frontend is available at http://localhost:5173. Process IDs and logs are written to **.run/**, which is excluded from Git. Stop the local processes before switching to the full Docker Compose stack so the services can release their ports.

To reuse previously built artifacts, the startup script supports **-SkipBuild**:

~~~powershell
pwsh -File scripts/Start-Local.ps1 -SkipBuild
~~~

See [docs/deployment.md](docs/deployment.md) for further deployment details.

## API overview

All frontend API calls go through the Gateway on port **8888**.

| Method | Endpoint | Description |
|---|---|---|
| **POST** | **/api/beneficiaries** | Create a beneficiary |
| **GET** | **/api/beneficiaries** | List beneficiaries; optional personType filter |
| **GET** | **/api/beneficiaries/{id}** | Retrieve a beneficiary |
| **POST** | **/api/transfers** | Create a transfer |
| **GET** | **/api/transfers** | List transfers; optional status and beneficiaryId filters |
| **GET** | **/api/transfers/{id}** | Retrieve a transfer |
| **POST** | **/api/transfers/{id}/execute** | Execute a pending transfer |
| **POST** | **/api/transfers/{id}/reject** | Reject a pending transfer |
| **POST** | **/api/transfers/{id}/cancel** | Cancel a pending transfer |
| **GET** | **/api/chat/tools** | List the assistant's available tools |
| **POST** | **/api/chat** | Send a message to the assistant |
| **DELETE** | **/api/chat/{sessionId}** | Clear one assistant conversation |

Sample requests for IntelliJ IDEA or the VS Code REST Client are in [requests.http](requests.http).

### Domain rules implemented in the prototype

- A Moroccan beneficiary RIB must contain 24 digits and pass the implemented check-key validation.
- Beneficiary names are required and limited to 100 characters.
- A transfer amount must be **strictly greater than 100 DH**, with at most two decimal places.
- A transfer must reference an existing beneficiary.
- The source-account balance check is deterministic and simulated; it does not debit or reserve funds.
- Only **PENDING** transfers can transition to **EXECUTED**, **REJECTED**, or **CANCELED**. Terminal-state changes are refused.

Commands that pass validation return **202 Accepted**. Typical error responses include **400 Bad Request** for invalid input or domain rules, **404 Not Found** for missing reads, and **409 Conflict** for duplicate beneficiaries or invalid transfer-state transitions.

## Testing and verification

Run the backend test suite:

~~~bash
mvn -B verify
~~~

Build the frontend:

~~~bash
cd frontend
npm ci
npm run build
~~~

The validation report records the following results from **December 7, 2026**:

| Validation | Result |
|---|---:|
| Maven tests | **73 passed** |
| HTTP / MCP / Gemini runtime checks | **37 passed** |
| Browser checks | **9 passed** |
| Docker containers | **8 healthy** |

The full verification run immediately before this README-only update completed successfully for the backend, frontend, and container-build jobs. This documentation update triggered a fresh workflow; its live status is available on the [GitHub Actions page](https://github.com/mustapha005/aarab-mustapha-examen-sd-enset/actions). The remote deployment job is skipped unless a self-hosted runner and the required GitHub environment secrets are configured.

- [Previous successful full verification run](https://github.com/mustapha005/aarab-mustapha-examen-sd-enset/actions/runs/47809895099)
- [Validation results](docs/validation-results.md)

These are the results recorded in the repository's validation evidence; they are not a claim that a production banking deployment has been independently audited.

## Security and limitations

This repository demonstrates distributed application patterns. It must **not** be used to process real money or real customer banking data.

Current prototype limitations:

- **No active user authentication or customer-level authorization.** The application runs with a shared demonstration view.
- **Simulated balances.** The transfer aggregate uses deterministic test balances. It does not debit accounts, reserve funds, or implement a real ledger.
- **No transfer idempotency key.** Repeating a create-transfer request can create another transfer.
- **H2 read models are in-memory.** Axon event history is persisted in Docker volumes; projections are rebuilt from events when services restart.
- **No production hardening.** TLS/mTLS, Keycloak/OIDC, JWT validation, customer ownership checks, distributed rate limiting, and production secret management are described as target controls, not as enabled features.

The AI assistant is intentionally read-only, but this does not replace server-side authorization or customer-data isolation. Do not expose the demo system publicly with real banking information.

See [docs/security.md](docs/security.md) for the proposed production security design and [docs/deployment.md](docs/deployment.md) for deployment notes.

## Project structure

~~~text
.
├── banking-api/          # Shared contracts, query messages, views, enums
├── beneficiary-service/  # Beneficiary domain, Axon aggregate, H2 projection, MCP
├── transfer-service/     # Transfer domain, Axon aggregate, H2 projection, MCP
├── chat-bot-service/     # Gemini assistant and MCP client
├── gateway-service/      # Reactive API Gateway
├── discovery-service/    # Eureka service registry
├── config-service/       # Spring Cloud Config Server
├── config-repo/          # Centralized application configuration
├── frontend/             # React + TypeScript + Vite application
├── docs/                 # Architecture, report, diagrams, screenshots, validation
├── output/pdf/           # Generated French examination report
├── scripts/              # Local startup, demo seed, smoke and report scripts
├── requests.http         # Ready-to-run API examples
├── docker-compose.yml
└── pom.xml               # Maven multi-module parent
~~~

## Documentation and deliverables

| Resource | Description |
|---|---|
| [French examination report (PDF)](output/pdf/rapport.pdf) | Full report for the examination |
| [Report source](docs/rapport.md) | Markdown source of the report |
| [Architecture diagram](docs/diagrams/architecture.svg) | Service-level architecture |
| [Global class diagram](docs/diagrams/class-diagram.svg) | Shared domain contracts |
| [Architecture notes](docs/architecture.md) | CQRS, event flow, and service interactions |
| [Security proposal](docs/security.md) | Proposed production security controls |
| [Deployment guide](docs/deployment.md) | Docker and Windows local setup |
| [Validation results](docs/validation-results.md) | Recorded automated verification evidence |
| [HTTP examples](requests.http) | API requests for manual testing |
| [Screenshots](docs/screenshots/) | UI and infrastructure evidence |

## Author

**Mustapha Aarab**  
Master SDIA — Systèmes Distribués et Intelligence Artificielle  
ENSET · Université Hassan II de Casablanca

Project developed for the *Examen Systèmes Distribués Agentiques* under **Pr. Mohamed Youssfi**.

---

<p align="center">
  <sub>Academic proof of concept · Distributed systems · Agentic applications</sub>
</p>
