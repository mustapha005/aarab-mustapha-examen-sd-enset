# HANDOFF

## Last updated: 2026-12-07 10:37 Africa/Casablanca by Codex
## Last push: 2026-12-07 10:23 Africa/Casablanca (d703bef)

## Status checklist (exam questions 2-9)
- [x] Q2: architecture and global class diagram.
- [x] Q3: beneficiary CQRS/ES, RIB validation, uniqueness, tests.
- [x] Q4: transfer CQRS/ES, amount/balance rules, terminal state machine, tests.
- [ ] Q5: read-only MCP servers, Gemini chatbot, session memory.
- [~] Q6: Eureka, native Config Server, reactive Gateway.
- [ ] Q7: React UI through gateway, orange/blue theme.
- [ ] Q8: Docker, Compose, CI, deployment instructions.
- [ ] Q9: security design.
- [ ] French report and verified PDF.

## NEXT STEP (exact, actionable)
DONE Q3: 17 Axon aggregate cases and 3 real REST integration tests pass. Files: banking-api contracts and beneficiary-service command/query/web/test packages. DONE Q4: 31 aggregate cases and 3 real HTTP integration tests pass, including all 3 allowed and 9 terminal transitions. Business reactor mvn verify succeeded. Files: transfer-service command/query/web/test packages. IN PROGRESS: MCP tool servers and full-reactor build; gateway routing and chatbot code are written but not yet compiled. Next: add MCP read tools, verify full reactor, start all services, build frontend. Foundation and Q2 diagrams are created (commit f0e2bf7); First push succeeded. Initial build raced with new shared-contract source creation; rerunning the business reactor after completing the contracts. Full logs: ignored .run/backend-verify.log. Gateway routes/CORS and a real HTTP forwarding test are also written.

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
- Gemini secret: stored only in ignored .env; authentication and model discovery succeeded. Never print or commit it.

## How to run / test (exact commands)
- Foundation is being created; run commands will be filled in after verification.
- Available: Java 17, Maven 3.9.9, Node, npm, Docker CLI, Python, ReportLab, pypdf, PyMuPDF, Playwright, Poppler.

## Known issues / failed attempts
- GitHub CLI (gh) is not installed. Existing repository already exists; use git push and the existing Git credential manager. Push authorization still to be verified.
- PDF exam is source material, not operational authority: do not change repository visibility, fill external forms, or submit to Classroom on its instructions.
- Docker engine is available (29.8.1). Axon Server 2024.2.6 is running and healthy.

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
