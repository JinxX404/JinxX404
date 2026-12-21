<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img alt="Moataz Mohammed - Full-Stack .NET Developer" src="assets/hero-light.svg" width="100%">
</picture>

<p align="center">
  <a href="#terminal">Terminal</a> ·
  <a href="#projects">Projects</a> ·
  <a href="#skills">Skills</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="docs/README.md">Docs</a> ·
  <a href="#contact">Contact</a>
</p>

<p align="center">
  <a href="https://moatazz.site/">Portfolio</a> ·
  <a href="https://www.linkedin.com/in/moatazxi/">LinkedIn</a> ·
  <a href="https://mostaql.com/u/MoatazXI">Mostaql</a> ·
  <a href="https://leetcode.com/u/MoatazXI/">LeetCode</a> ·
  <a href="mailto:moatazmuhammedmuhammed@gmail.com">Email</a>
</p>

> **Demo only - `demo/readme-2027`.** A merged A+B+C concept: **A** paper/orange editorial hero, **B** terminal, **C** docs structure. Opened as a pull request for preview; not merged to `main`.

## Terminal

```bash
$ whoami
moataz-mohammed  # Full-Stack .NET Developer, Cairo, Egypt

$ cat focus.txt
ASP.NET Core backends · clean architecture · React frontends

$ ls projects/
LMS/  SmartCourt/  E-Commerce/  BookNest/  Portfolio/

$ echo $STATUS
Open to freelance work and full-time opportunities
```

## Docs

This profile is organised like documentation - start here, go deeper in [`docs/`](docs/README.md):

| Page | What you will find |
| --- | --- |
| [docs/README.md](docs/README.md) | Index and reading order |
| [docs/projects.md](docs/projects.md) | Selected work, stacks, and links |
| [docs/architecture.md](docs/architecture.md) | How I structure full-stack apps |

```text
JinxX404/
|-- README.md            # you are here
|-- assets/
|   |-- hero-light.svg   # paper/orange hero (light)
|   `-- hero-dark.svg    # paper/orange hero (dark)
`-- docs/
    |-- README.md
    |-- projects.md
    `-- architecture.md
```

## Projects

| Project | What it is | Stack | Link |
| --- | --- | --- | --- |
| **Learning Management System** | Courses, enrolment, and role-based access for admins, instructors, and students | ASP.NET MVC, C#, SQL Server, EF Core, Identity | [Repository](https://github.com/JinxX404/Learning_Management_System_LMS) |
| **SmartCourt** | Court booking / management system | C#, .NET | [Repository](https://github.com/JinxX404/SmartCourt) |
| **E-Commerce** | Storefront and ordering flow | ASP.NET Core, C# | [Repository](https://github.com/JinxX404/E-Commerce) |
| **ITI Examination System** | Exams, questions, and results | SQL, C# | [Repository](https://github.com/JinxX404/ITI-examination-system) |
| **BookNest** | Book platform with caching and containerised services | Django, PostgreSQL, Redis, Docker | See [docs/projects.md](docs/projects.md) |
| **Personal Portfolio + CMS** | Portfolio with an admin CMS for content | React, Supabase, PostgreSQL, Tailwind CSS | [Live site](https://moatazz.site/) · [Repository](https://github.com/JinxX404/My-Personal-Portfolio) |

More experiments: [linkly](https://github.com/JinxX404/linkly) · [Problem Solving Solutions](https://github.com/JinxX404/ProblemSolving_Solutions) · [All repositories](https://github.com/JinxX404?tab=repositories)

## Skills

<p>
  <img alt="C#" src="https://img.shields.io/badge/C%23-EA580C?style=flat-square&logo=csharp&logoColor=white">
  <img alt=".NET" src="https://img.shields.io/badge/.NET-EA580C?style=flat-square&logo=dotnet&logoColor=white">
  <img alt="ASP.NET Core" src="https://img.shields.io/badge/ASP.NET_Core-EA580C?style=flat-square&logo=dotnet&logoColor=white">
  <img alt="React" src="https://img.shields.io/badge/React-EA580C?style=flat-square&logo=react&logoColor=white">
  <img alt="Next.js" src="https://img.shields.io/badge/Next.js-EA580C?style=flat-square&logo=nextdotjs&logoColor=white">
  <img alt="Angular" src="https://img.shields.io/badge/Angular-EA580C?style=flat-square&logo=angular&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-EA580C?style=flat-square&logo=typescript&logoColor=white">
  <img alt="Node.js" src="https://img.shields.io/badge/Node.js-EA580C?style=flat-square&logo=nodedotjs&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-EA580C?style=flat-square&logo=postgresql&logoColor=white">
  <img alt="MySQL" src="https://img.shields.io/badge/MySQL-EA580C?style=flat-square&logo=mysql&logoColor=white">
  <img alt="Redis" src="https://img.shields.io/badge/Redis-EA580C?style=flat-square&logo=redis&logoColor=white">
  <img alt="Docker" src="https://img.shields.io/badge/Docker-EA580C?style=flat-square&logo=docker&logoColor=white">
  <img alt="Git" src="https://img.shields.io/badge/Git-EA580C?style=flat-square&logo=git&logoColor=white">
</p>

| Area | Tools |
| --- | --- |
| Backend | C#, ASP.NET Core / MVC, EF Core, Identity, REST APIs, Django, Node.js |
| Frontend | React, Next.js, Angular, TypeScript, JavaScript, Tailwind CSS |
| Data | SQL Server, PostgreSQL, MySQL, Redis, Supabase |
| Workflow | Git, GitHub, Docker, Swagger / OpenAPI |

## Architecture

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

Thin controllers, business rules in services, DTOs at the boundary, and a database I can explain query by query. Details in [docs/architecture.md](docs/architecture.md).

<details>
<summary><strong>بالعربية - نبذة سريعة</strong></summary>

<div dir="rtl" lang="ar">

أنا معتز محمد، مطوّر ويب متكامل (Full-Stack) متخصص في ‎.NET‎ من القاهرة، مصر. أبني تطبيقات ويب نظيفة وقابلة للتوسع باستخدام ‎ASP.NET Core‎ و‎React‎ وقواعد بيانات ‎SQL Server‎ و‎PostgreSQL‎. أهتم بالهندسة النظيفة وتجربة مستخدم واضحة، وأنا متاح للعمل الحر والفرص الوظيفية.

- الموقع الشخصي: [moatazz.site](https://moatazz.site/)
- البريد الإلكتروني: [moatazmuhammedmuhammed@gmail.com](mailto:moatazmuhammedmuhammed@gmail.com)

</div>

</details>

## Contact

- Portfolio: [moatazz.site](https://moatazz.site/)
- Email: [moatazmuhammedmuhammed@gmail.com](mailto:moatazmuhammedmuhammed@gmail.com)
- LinkedIn: [linkedin.com/in/moatazxi](https://www.linkedin.com/in/moatazxi/)
- Mostaql: [mostaql.com/u/MoatazXI](https://mostaql.com/u/MoatazXI)
- LeetCode: [leetcode.com/u/MoatazXI](https://leetcode.com/u/MoatazXI/)

---

<p align="center"><sub>Demo README on <code>demo/readme-2027</code> - paper, orange, and a terminal. Not merged.</sub></p>
