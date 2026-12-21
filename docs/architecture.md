# Architecture

How I like to structure a full-stack app: a thin client, a typed API, clear service boundaries, and a database I can reason about.

```mermaid
flowchart LR
  UI["React / Razor UI"] --> API["ASP.NET Core API"]
  API --> AUTH["Identity / Auth"]
  API --> SVC["Application services"]
  SVC --> EF["EF Core"]
  EF --> DB[("SQL Server / PostgreSQL")]
  SVC --> CACHE[("Redis cache")]
  API --> DOCS["Swagger / OpenAPI"]
```

- **Clean layers:** controllers stay thin; business rules live in services.
- **Typed contracts:** DTOs in, DTOs out - no leaking entities.
- **Boring data:** migrations, indexes, and queries I can explain.

[Back to docs](README.md) / [Profile README](../README.md)
