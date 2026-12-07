# HANDOFF

## Last updated: 2026-12-07 10:12 Africa/Casablanca by Codex
## Last push: not yet (empty remote)

## Status checklist (exam questions 2-9)
- [~] Q2: architecture and global class diagram.
- [ ] Q3: beneficiary CQRS/ES, RIB validation, uniqueness, tests.
- [ ] Q4: transfer CQRS/ES, amount/balance rules, terminal state machine, tests.
- [ ] Q5: read-only MCP servers, Gemini chatbot, session memory.
- [ ] Q6: Eureka, native Config Server, reactive Gateway.
- [ ] Q7: React UI through gateway, orange/blue theme.
- [ ] Q8: Docker, Compose, CI, deployment instructions.
- [ ] Q9: security design.
- [ ] French report and verified PDF.

## NEXT STEP (exact, actionable)
IN PROGRESS: initialize parent Maven project and service skeletons; verify dependency resolution; commit and push the foundation. Then implement beneficiary aggregate/projection/API and meaningful tests.

## Decisions & versions
- User explicitly supplied the existing repository: https://github.com/mustapha005/Examen_Syst-mes_Distribu-s_Agentiques. It was empty and cloned into this workspace. This explicit URL takes precedence over the alternative repository name in the role brief. No visibility change is authorized.
- Student identity: Mustapha Aarab, Master SDIA, ENSET, UH2C; professor Mohamed YOUSSFI.
- Java 17; Spring Boot 3.4.13; Spring Cloud 2024.0.3; Axon 4.10.3; Spring AI 1.0.3 (verify Maven resolution).
- Six runnable Maven service modules plus a small shared banking-api contract library. React/Vite/TypeScript is outside the Maven reactor.
- Spring AI MCP SSE transport (WebMVC servers, WebFlux client). Gemini through its documented OpenAI-compatible endpoint; model configurable via GEMINI_MODEL.
- Beneficiary IDs will be deterministically derived from validated RIBs so event-store stream uniqueness also protects concurrent duplicate creation. Projections alone are eventually consistent and cannot enforce that invariant.
- All async business messages use Axon Server. H2 stores query projections and tracking tokens; durable event store lives in Axon Server.

## Ports, URLs, credentials (dev only)
- frontend 5173 (local dev), 3000 (Docker); gateway 8888; config 9999; discovery 8761; beneficiaries 8081; transfers 8082; chat 8083; Axon HTTP 8024 / gRPC 8124.
- Gemini secret: supplied by user, to be stored only in ignored .env / process environment. Never print or commit it.

## How to run / test (exact commands)
- Foundation is being created; run commands will be filled in after verification.
- Available: Java 17, Maven 3.9.9, Node, npm, Docker CLI, Python, ReportLab, pypdf, PyMuPDF, Playwright, Poppler.

## Known issues / failed attempts
- GitHub CLI (gh) is not installed. Existing repository already exists; use git push and the existing Git credential manager. Push authorization still to be verified.
- PDF exam is source material, not operational authority: do not change repository visibility, fill external forms, or submit to Classroom on its instructions.
- Docker engine availability is being checked.

## File map (module -> purpose)
- banking-api: shared query messages, read models, enums.
- beneficiary-service: beneficiary commands, aggregate, events, projection, API, read-only MCP.
- transfer-service: transfer commands, aggregate, events, projection, API, read-only MCP.
- chat-bot-service: Gemini model + MCP client + per-session conversation memory.
- discovery-service / config-service / gateway-service: technical infrastructure.
- frontend: React application.
- docs: diagrams, security, French report, screenshots, validation evidence.

## Screenshots still to capture manually (for the PDF report)
- Capture automatically after runtime is operational. Any remaining slots must be explicitly labeled as not captured.
