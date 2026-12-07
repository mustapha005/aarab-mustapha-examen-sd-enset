# Agentic Banking

**Mustapha Aarab - Master SDIA - ENSET, UH2C**  
Examen Systèmes Distribués Agentiques - Pr. Mohamed YOUSSFI.

Spring Boot 3 / Java 17 microservices with Axon CQRS + Event Sourcing, H2 read models, Spring Cloud Eureka/Config/Gateway, read-only MCP tools, a Gemini assistant, and React.

The French UI includes a dashboard, beneficiary creation and filtering, transfer creation and terminal-state actions, and an assistant that can only read business data. All UI requests pass through the reactive Gateway.

## Quick start

Requires Docker Compose and Python 3 for the optional seed and smoke scripts.

```bash
git clone https://github.com/mustapha005/Examen_Syst-mes_Distribu-s_Agentiques.git
cd Examen_Syst-mes_Distribu-s_Agentiques
cp .env.example .env
# Set GEMINI_API_KEY in .env; leave the file untracked.
docker compose up -d --build --wait --wait-timeout 300
python scripts/seed_demo.py
python scripts/smoke.py --chat
# Open http://localhost:3000
docker compose ps
docker compose logs --tail=50 gateway-service
```

For local Windows development with Java 17, Maven and Node 22+, run `pwsh -File scripts/Start-Local.ps1`; the UI is then at `http://localhost:5173`. Stop those processes with `pwsh -File scripts/Stop-Local.ps1` before switching to the full Docker stack. Detailed instructions: [deployment](docs/deployment.md).

## Modules and ports

| Module | Purpose | Port |
|---|---|---|
| banking-api | Shared query messages, read models, enums | Library |
| config-service | Native Spring Cloud Config, `config-repo/` | 9999 |
| discovery-service | Eureka server | 8761 |
| gateway-service | Reactive, Eureka-backed API routing and CORS | 8888 |
| beneficiary-service | CQRS/ES, RIB validation, H2 projection, MCP | 8081 |
| transfer-service | CQRS/ES, amount/balance/state rules, H2, MCP | 8082 |
| chat-bot-service | Gemini + MCP client, bounded session memory | 8083 |
| frontend | React, Vite, TypeScript, Nginx | 3000 / dev 5173 |
| Axon Server | Command/query broker and durable event store | 8024 / 8124 |

## Verification and behavior

```bash
mvn -B verify
cd frontend
npm ci
npm run build
```

Aggregate fixtures cover RIB keys, required fields, amounts strictly above 100 DH, deterministic balance limits, all three allowed transitions and all nine terminal-state attempts. HTTP integration tests exercise projections, filters and error responses. Gateway tests forward real HTTP requests; chatbot tests check memory isolation, clearing and a read-only tool allowlist.

Commands return HTTP **202** with the aggregate ID; reads may lag while the projection catches up. The UI waits for the read model after successful commands. Invalid input/rules return **400**, missing reads **404**, and duplicate RIBs or terminal-state changes **409**.

Fake source accounts: `011780000000000000000125` has **50,000 DH**, `011780000000000000000222` has **500 DH**, and `011780000000000000000319` has **100 DH**. This is a deterministic balance check, without debits/reservations. All other account suffixes use the rule documented in the aggregate. Seed data is explicitly marked `DEMO`.

Gemini uses Spring AI's native Google GenAI integration, with thought signatures preserved during tool calls. The chatbot uses Spring AI 1.1.8; business MCP servers use 1.0.3. Both are verified on Spring Boot 3.4.13. The model defaults to `gemini-3.5-flash-lite` and can be changed with `GEMINI_MODEL`. Business services expose **six read-only tools over MCP SSE**. No write tool is exposed or accepted by the assistant. The key is only read by the backend from the environment.

The app currently runs in development mode with a shared demo view. [Security design](docs/security.md) covers Keycloak/OIDC, JWT validation, ownership checks, TLS/mTLS, Axon access control and rate limiting; those production controls are not claimed as implemented.

## Exam deliverables

- [Architecture](docs/architecture.md) and [global class diagram](docs/class-diagram.md), both in Mermaid.
- [Security proposal](docs/security.md), [deployment guide](docs/deployment.md), and [sample HTTP requests](requests.http).
- [HANDOFF.md](HANDOFF.md): completed work, exact next step, versions, current limitations and last confirmed push.
- [French report (PDF)](output/pdf/rapport.pdf), [Markdown source](docs/rapport.md), and [captured screenshots](docs/screenshots).
- [Verified results](docs/validation-results.md): **73 Maven tests, 37 runtime checks, 9 browser checks, 8 healthy containers**.
- [Passing GitHub Actions run](https://github.com/mustapha005/Examen_Syst-mes_Distribu-s_Agentiques/actions/runs/47800713809): backend, frontend and container builds. Remote deployment remains an explicit manual job.

The supplied GitHub repository is retained as requested. The exam's preferred naming convention is `aarab-mustapha-examen-sd-enset`; repository visibility is controlled by its owner.
