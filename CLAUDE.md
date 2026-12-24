# Slowglass

A personal, self-hosted EPUB reader. It turns web pages (mostly Substack posts and developer blogs) into EPUBs to read, bookmark, highlight, annotate and ask AI about, on a phone or MacBook, online or offline. Requirements: https://claude.ai/artifact/2GoxZYERMP7uikHTNQVj38

## Commands

<!-- TODO: fill in once the scaffold exists: backend tests, frontend tests, e2e, dev server. -->

## Architecture

- Frontend: installable web app (PWA) in TypeScript, React, Tailwind and Vite. Tests: Vitest, React Testing Library, MSW.
- Backend: Python (uv), FastAPI and PostgreSQL, run in Docker. Tests: pytest.
- E2E: Playwright.
- EPUB rendering
- Hosting: baremetal running Docker, reached over Tailscale with HTTPS. CI/CD: GitHub Actions.

## Rules

- Never rewrite article text. Conversion, AI included, may choose what to keep but never changes the words.
- Never overwrite a converted EPUB. Converting again creates a new version, so highlights don't break.
- Offline first: the app reads and writes on the device, and the network is only for sync.
- The backend's OpenAPI spec is the contract. The TypeScript client and MSW handlers are generated from it; never write API types by hand.
- Each highlight stores its position and the quoted text, so it can be found again if the position fails.

## Testing

- Test through public interfaces: the HTTP API and the app UI.
- Mock only third-party integrations (the AI models, fetching web pages). Postgres and the filesystem stay real.
- Converter: golden-file tests over saved pages; never hit the network.
- Integration: through the HTTP API against a real Postgres.

## Gotchas

- iOS has no background sync: changes upload only while the app is open and online. That is why this should be server side.
- On iPhone the app must be added to the Home Screen, or Safari can clear its storage after 7 days.
- The iPhone runs one VPN at a time, so Tailscale can't run alongside Mullvad.
- Docker on macOS runs in a VM that must start at login, or the server won't come back after a reboot.
