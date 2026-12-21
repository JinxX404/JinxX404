# Architecture

How I structure a full-stack app: a thin client, a typed API, clear service boundaries, and a database I can reason about.

```mermaid
flowchart LR
    UI["Angular UI"] --> API["ASP.NET Core API"]
    API --> AUTH["Identity / JWT auth"]
    API --> SVC["Application services"]
    SVC --> REPO["Repository + unit of work"]
    REPO --> EF["EF Core"]
    EF --> DB[("SQL Server")]
    SVC --> CACHE[("Redis cache")]
    API --> DOCS["Swagger / OpenAPI"]
    API --> RT["SignalR realtime"]
```

## Principles

- **Clean layers.** Controllers stay thin; business rules live in services; data access hides behind repositories.
- **Typed contracts.** DTOs in, DTOs out — entities never leak to the client, and validation runs before the service layer.
- **Auth first.** Roles and permissions are designed with the schema, not bolted on after the features.
- **State machines over if-piles.** Booking slots, orders and exam sessions are explicit states with guarded transitions.
- **Boring data.** Migrations, indexes and queries I can explain; no magic.
- **Document the why.** READMEs explain decisions, not just setup steps.

## This profile, as a system

Even this README is built like a product:

- Hand-written animated SVGs (SMIL) for the hero and project cards — no JavaScript, no external images.
- `scripts/generate_stats.py` + `stats.yml` render the stats cards from the GitHub API daily.
- `snake.yml` publishes the contribution snake to the `output` branch daily.
- Light/dark via `<picture>` + `prefers-color-scheme`; mobile via fluid widths and stacking cards.

---

[Back to docs](README.md) · [Profile README](../README.md)
