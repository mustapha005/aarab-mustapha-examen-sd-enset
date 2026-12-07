# HANDOFF

## Last updated: 2026-12-07 11:45 Africa/Casablanca by Codex
## Last push: 2026-12-07 11:43 Africa/Casablanca (693ae3c; confirmed before this handoff-only commit)

## Status checklist (exam questions 2-9)
- [x] Q2: architecture, global domain class diagram, complementary CQRS diagram; Mermaid + PNG/SVG.
- [x] Q3: beneficiary CQRS/event sourcing, Moroccan RIB key, required fields, concurrent RIB uniqueness, projection and REST.
- [x] Q4: transfer rules, deterministic balance, all 3 allowed and 9 forbidden transitions, query filters and REST.
- [x] Q5: 6 read-only MCP tools, real Gemini answers, isolated bounded session memory, clear endpoint, write refusal verified.
- [x] Q6: native Config Server, Eureka registration, reactive discovery-based Gateway and CORS.
- [x] Q7: responsive React orange/blue UI, beneficiaries, transfers, confirmations, French errors, assistant and author footer.
- [x] Q8: 7 multi-stage images, 8 healthy Compose containers, CI passing, explicit optional deployment job.
- [x] Q9: detailed Keycloak/OIDC/JWT/ownership/TLS/rate-limit security design (implementation is optional and not enabled).
- [x] French Markdown report and rendered/visually inspected PDF, actual screenshots and machine-readable evidence.

## NEXT STEP (exact, actionable)
DONE: requested implementation, all live checks, screenshots, final PDF, GitHub push and delivery CI are complete. App remains running at http://localhost:3000. No required work remains. On resumption, inspect git status and origin/main before changing anything. Never redo finished work.

## Decisions & versions
- Repository explicitly supplied by the user is origin: https://github.com/mustapha005/Examen_Syst-mes_Distribu-s_Agentiques ; branch main. It was empty at the start. The explicit URL takes precedence over the role brief's alternative name aarab-mustapha-examen-sd-enset. Visibility was not changed; no external form or Classroom submission was performed.
- Author: Mustapha Aarab, Master SDIA, ENSET, UH2C; Pr. Mohamed YOUSSFI. Local git user.name is Mustapha Aarab.
- Java 17; Maven 3.9.9 local / 3.9.11 Docker; Spring Boot 3.4.13; Spring Cloud 2024.0.3; Axon BOM 4.10.3; Axon Server 2024.2.6; Springdoc 2.8.9.
- Business MCP servers: Spring AI 1.0.3, WebMVC SSE. Chat overrides only its Spring AI BOM to 1.1.8, native Google GenAI + MCP WebFlux client. All were compiled and run on Boot 3.4.13.
- Gemini: gemini-3.5-flash-lite, include-thoughts=true, thinking-level=LOW, max-output-tokens=8192. Native integration preserves thought signatures. MAX_TOKENS answers are rejected instead of returning truncated banking identifiers.
- Frontend: React 19.1.1, TypeScript 5.8.3, Vite 6.3.5; Docker Node 22.12 + Nginx 1.27. Theme variables are in frontend/src/styles.css.
- Beneficiary IDs are derived from the validated RIB. Axon stream uniqueness prevents concurrent duplicates; the H2 lookup only improves the error message.
- Axon list queries use concrete BeneficiaryList/TransferList envelopes so Jackson retains generic item types. REST still returns JSON arrays.
- H2 projections/tracking tokens are in memory and rebuild from persistent Axon events on restart; replay was actually checked. Axon name and internal hostname remain axon-server in both run modes; only its advertised client hostname changes.

## Ports, URLs, credentials (dev only)
- Active Docker UI: http://localhost:3000 ; Gateway: http://localhost:8888 ; Eureka: http://localhost:8761 ; Config: http://localhost:9999 ; Axon dashboard: http://localhost:8024 / gRPC 8124.
- Beneficiaries 8081, transfers 8082, chat 8083. Local Vite mode uses 5173 (currently stopped; do not start it over the Docker stack).
- Gemini key is only in ignored .env / backend process environment. Never print or commit it. .env.example has placeholders. check_secrets.py checks tracked files and git history without printing values.
- H2 dev: sa / empty password. Demo mode has no authentication. Axon access control token is optional and unset in this dev setup.

## How to run / test (exact commands)
```powershell
docker compose up -d --build --wait --wait-timeout 300
python -X utf8 scripts/seed_demo.py
python -X utf8 scripts/smoke.py --chat --base http://127.0.0.1:8888
mvn -B verify
cd frontend
npm ci
npm run build
cd ..
python -m pip install -r scripts/requirements.txt
python -m playwright install chromium
python -X utf8 scripts/browser_check.py --base http://localhost:3000 --chat
python -X utf8 scripts/collect_validation.py
python -X utf8 scripts/render_evidence.py
python -X utf8 scripts/export_report.py
python scripts/check_secrets.py
```
- Diagram refresh (when Mermaid sources change): python scripts/render_diagrams.py . It downloads pinned Mermaid 10.9.3 into ignored .run on first use.
- Local Windows alternative: stop the Docker stack with docker compose stop; then pwsh -File scripts/Start-Local.ps1 . Stop local PIDs with pwsh -File scripts/Stop-Local.ps1 before switching back to Docker. Do not delete Axon volumes.
- Re-running smoke/browser creates identifiable test records through the APIs. seed_demo.py is idempotent for its named DEMO examples. Eureka/cache warmup is handled by the HTTP helper.

## Verified results
- 73 Maven cases: beneficiary aggregate 20, beneficiary HTTP 3, wire serialization 2, transfer aggregate 38, transfer HTTP 3, chat 4, gateway HTTP/CORS 3. No failed or skipped cases.
- 37 runtime checks passed, including concurrent duplicate creation (202/409), all terminal changes, Config/Eureka, six MCP tools, real Gemini tool trace, matching actual pending IDs, write refusal with unchanged records, and session clearing.
- 9 browser checks passed at desktop and 390px mobile, including actual create/validate/execute/chat flows. No uncaught JavaScript errors.
- Seven images built; all eight Compose containers healthy. The app remains running.
- GitHub Actions run 47800713809 passed backend, frontend and containers for final application code 84cd5a7. Delivery/report commit 693ae3c also passed all three jobs in run 47802567030. The remote deploy job was intentionally skipped. Code-run evidence: docs/ci-verification.json.
- Report: docs/rapport.md and output/pdf/rapport.pdf. Final PDF has 19 pages; pages rendered and inspected; French identity/text checked; captions kept with figures and text bounded to pages.
- Detailed evidence: docs/verification.json, docs/browser-verification.json, docs/validation-summary.json, docs/validation-results.md and docs/screenshots/.

## Known issues / failed attempts
- Resolved: remote Axon collection responses lost item types. Arrays alone were insufficient because Axon converted them to lists before serialization. Typed response envelopes and query-bus + Jackson round-trip regressions fixed this; actual remote list queries and replay pass.
- Resolved: Gemini 2.5 Flash was listed but unavailable for generation to this account. Current 3.5 Flash-Lite works. The older OpenAI adapter dropped thought signatures; native Google GenAI 1.1.8 fixes the tool loop. LOW/8192 and a truncation guard avoid incomplete IDs.
- Resolved: changing Axon's client hostname initially changed its default node/internal identity. Explicit stable name + internal-hostname fix startup without deleting data.
- GitHub CLI is absent, but git push through the existing credential manager and the GitHub connector both work. No PUSH BLOCKED condition.
- Intended POC limits: shared demo view without login/customer ownership; deterministic balance check without reservations or debits; no HTTP idempotency keys for transfers; single Axon node. Security controls are a written design, not claimed as active.
- Remote deployment requires a self-hosted Linux runner labeled banking and GitHub secrets. No remote host was deployed or newly provisioned.

## File map (module -> purpose)
- banking-api: enums, read models, query messages and typed list response envelopes.
- beneficiary-service: commands/events/aggregate, JPA projection, REST, read-only MCP, aggregate/HTTP/wire tests.
- transfer-service: commands/events/state machine, JPA projection, REST, read-only MCP, aggregate/HTTP tests.
- chat-bot-service: native Gemini, MCP client, allowlisted callbacks, session memory, output completeness guard and tests.
- discovery-service / config-service / gateway-service: Eureka, centralized native config, reactive routing/CORS.
- config-repo: central settings served to all clients.
- frontend: banking UI and Nginx proxy; all business/chat traffic uses Gateway.
- scripts: startup/shutdown, seed, HTTP smoke, browser checks, evidence, Mermaid/PDF rendering and secret scanning.
- docs: architecture, security, deployment, French report, real screenshots and validation JSON/Markdown.
- output/pdf/rapport.pdf: final export. .run contains ignored logs, temporary renders and previous local process diagnostics.

## Screenshots still to capture manually (for the PDF report)
None. Dashboard, beneficiaries, invalid RIB, transfers, actual Gemini response, mobile, Eureka, Axon and generated test summary are captured in docs/screenshots/.
