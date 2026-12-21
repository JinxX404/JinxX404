<p align="center">
  <img src="assets/2030-01/hero-os.svg" alt="MOATAZ OS 2030 - a spatial glass desktop for Moataz Mohammed, full-stack .NET developer in Assiut, Egypt" width="100%" />
</p>

<p align="center">
  <a href="https://moatazz.site/"><img alt="Portfolio" src="https://img.shields.io/badge/PORTFOLIO-moatazz.site-0ea5e9?style=for-the-badge" /></a>
  <a href="https://www.linkedin.com/in/moatazxi/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-moatazxi-6366f1?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
  <a href="mailto:moatazmuhammed404@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-moatazmuhammed404%40gmail.com-a855f7?style=for-the-badge&logo=gmail&logoColor=white" /></a>
  <a href="https://leetcode.com/u/MoatazXI/"><img alt="LeetCode" src="https://img.shields.io/badge/LeetCode-MoatazXI-ec4899?style=for-the-badge&logo=leetcode&logoColor=white" /></a>
</p>

<p align="center">
  <a href="#boot-sequence">Boot</a> ·
  <a href="#installed-apps--selected-work">Apps</a> ·
  <a href="#system-architecture">Architecture</a> ·
  <a href="#kernel-interface-and-data">Stack</a> ·
  <a href="#runtime-history">History</a> ·
  <a href="#the-2030-update">2030 update</a> ·
  <a href="#open-the-contact-dock">Contact</a>
</p>

---

## Boot sequence

```text
MOATAZ OS 2030.1  ·  spatial glass edition
────────────────────────────────────────────
[ok] identity      Moataz Mohammed (@JinxX404)
[ok] role          Full-Stack .NET Developer
[ok] base          Assiut, Egypt · working worldwide, remotely
[ok] kernel        ASP.NET Core · EF Core · SQL Server
[ok] interface     Angular · React · Next.js · TypeScript
[ok] experience    2 years shipping web applications
[ok] status        open to full-time roles and freelance work
```

I build complete web products, not disconnected screens: a typed API and a clean domain model underneath, a fast and honest interface on top, and the unglamorous middle — auth, roles, validation, caching, deployment — treated as part of the design instead of an afterthought. My home stack is **ASP.NET Core + EF Core + SQL Server + Angular**, and I reach for React, Next.js, Node.js, Django, or PostgreSQL when the product asks for them.

> The operating system is a metaphor. The engineering underneath it is real: every app, version, and date below comes from my [portfolio](https://moatazz.site/) and my public repositories.

## Who is running this system

- **Based in Assiut, Egypt**, working remotely with clients and teams in Egypt and Saudi Arabia.
- **Freelance full-stack developer since March 2026**, delivering bilingual business websites, dashboards, and AI-assisted tools.
- **IT graduate** (B.Sc., Egyptian E-Learning University, GPA 3.74, ranked 4th in my class), currently in the ITI 9-month Professional Web Development track and a DEPI .NET graduate.
- I care about **clean architecture, role-based access, database performance, and interfaces that stay usable on a phone** — in that order, every time.
- Currently exploring **AI product features** (chat, retrieval, smart search) as first-class parts of ordinary business software.

## Installed apps · selected work

| App | Release | What it does | Built with |
| --- | --- | --- | --- |
| **MOSTASHAR** | 2026 | AI legal marketplace with lawyer matching, smart search, case management, and real-time chat | ASP.NET Core, Angular, SQL Server, SignalR, Redis |
| **JOBTRACKER** | 2026 | AI job-application tracker: Gmail sync, pipeline board, interview calendar, AI cover letters, analytics | Next.js, TypeScript, PostgreSQL, Supabase, Groq AI |
| **FREELANCE BRAIN** | 2026 | AI knowledge assistant that answers from your own documents and spreadsheets, with source citations | Next.js, TypeScript, PostgreSQL, pgvector, Gemini |
| **ACADEMIX LMS** | 2026 | Learning management system with role-based access, grading workflows, dashboards, and reporting | ASP.NET Core MVC, SQL Server, Entity Framework |
| **BOOKNEST** | 2025 | Bookstore platform with catalog, cart, orders, reviews, wishlist, and Stripe checkout | Django, PostgreSQL, Redis, Docker |

More detail, screenshots, and case notes for each app live on **[moatazz.site](https://moatazz.site/)**.

### App library · also installed

| App | Release | Notes |
| --- | --- | --- |
| Personal Blog CMS | 2026 | React + Supabase CMS with auth, post management, and SEO metadata |
| Smart Exam System | 2026 | Online exams with auto-grading, timed sessions, and results dashboards |
| Rainbow Kidz | 2026 | Bilingual nursery website for a Saudi client, with registration flow |
| Power Saving Systems | 2026 | Smart-home company site in Jeddah with services and lead capture |
| Lamsa Printing | 2026 | Printing-services site in Riyadh with a quote-request flow |
| Takamul Security | 2026 | Security-systems site in Dammam with service catalog and contact routing |

### Open-source windows · public repositories

- [**BookNest_fullstack**](https://github.com/JinxX404/BookNest_fullstack) — the bookstore above, in the open.
- [**LMS**](https://github.com/JinxX404/LMS) — learning management system on ASP.NET Core MVC and SQL Server.
- [**E-Commerce**](https://github.com/JinxX404/E-Commerce) — storefront built with vanilla HTML, CSS, and JavaScript.
- [**My-Personal-Portfolio**](https://github.com/JinxX404/My-Personal-Portfolio) — an earlier portfolio build.
- [**SmartCourt**](https://github.com/JinxX404/SmartCourt) · [**ITI-examination**](https://github.com/JinxX404/ITI-examination) · [**mini-auth-console**](https://github.com/JinxX404/mini-auth-console) — C# systems and auth practice.
- [**ProblemSolving**](https://github.com/JinxX404/ProblemSolving) — Java problem-solving drills, paired with [LeetCode](https://leetcode.com/u/MoatazXI/).

## System architecture

How a typical product leaves this machine:

```mermaid
flowchart LR
    U["User on phone or desktop"] --> UI["Interface layer<br/>Angular / React / Next.js"]
    UI --> API["Kernel<br/>ASP.NET Core Web API"]
    API --> AUTH["Auth and roles<br/>JWT · RBAC"]
    API --> DB[("Data layer<br/>SQL Server / PostgreSQL")]
    API --> CACHE["Cache and realtime<br/>Redis · SignalR"]
    API --> AI["AI services<br/>chat · search · retrieval"]
    API --> SHIP["Delivery<br/>Docker · Git · CI"]
```

## Kernel, interface, and data

<p align="center">
  <img src="https://skillicons.dev/icons?i=dotnet,cs,angular,react,nextjs,ts,js,nodejs,postgres,mysql,redis,docker,git" alt="Core stack icons: .NET, C#, Angular, React, Next.js, TypeScript, JavaScript, Node.js, PostgreSQL, MySQL, Redis, Docker, Git" />
</p>

| Layer | Daily drivers | Also in the toolbox |
| --- | --- | --- |
| **Kernel / backend** | ASP.NET Core, C#, EF Core, Web APIs, JWT, SignalR | Node.js, Express, Django, REST design |
| **Interface / frontend** | Angular, TypeScript, RxJS, Tailwind CSS | React, Next.js, HTML5, CSS3, Bootstrap |
| **Data** | SQL Server, PostgreSQL, database design, query tuning | MySQL, Redis, Supabase, pgvector |
| **Delivery** | Git, GitHub, Docker, clean architecture | Agile delivery, SEO basics, bilingual RTL/LTR layouts |

## Background processes · services

- **`build-product`** — full-stack web applications from schema to deployed UI.
- **`api-and-data`** — REST APIs, authentication, role-based access, and database design that survives growth.
- **`ai-features`** — chat assistants, document Q&A with citations, smart search, and AI-generated drafts inside real workflows.
- **`business-sites`** — fast bilingual company websites with lead capture, built to be found and to convert.
- **`rescue-and-refine`** — performance passes, UI polish, and finishing half-built dashboards.

## Runtime history

| Period | Process | Notes |
| --- | --- | --- |
| Mar 2026 — now | Freelance Full-Stack Developer | Bilingual business sites and AI-assisted tools for clients in Egypt and Saudi Arabia |
| Oct 2025 — Aug 2026 | ITI, Professional Web Development | 9-month intensive track: .NET, Angular, databases, software engineering |
| Jun — Dec 2025 | DEPI, .NET Web Development | ASP.NET Core, EF Core, SQL Server, and a graduation project |
| Oct 2021 — Jun 2025 | B.Sc. Information Technology, EELU | GPA 3.74 · ranked 4th in class · based in Assiut, Egypt |

## System monitor

<p align="center">
  <img src="assets/2030-01/monitor.svg" alt="Animated MOATAZ OS system monitor with capability meters" width="100%" />
</p>

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=JinxX404&show_icons=true&hide_border=true&bg_color=0a1030&title_color=7dd3fc&text_color=e2e8f0&icon_color=f472b6" alt="GitHub stats for JinxX404" height="165" />
  <img src="https://streak-stats.demolab.com/?user=JinxX404&hide_border=true&background=0a1030&ring=22d3ee&fire=f472b6&currStreakLabel=7dd3fc&currStreakNum=f8fafc&sideNums=f8fafc&sideLabels=bae6fd&dates=94a3b8" alt="GitHub contribution streak for JinxX404" height="165" />
</p>

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=JinxX404&layout=compact&hide_border=true&bg_color=0a1030&title_color=7dd3fc&text_color=e2e8f0" alt="Most used languages for JinxX404" height="165" />
</p>

## Permissions I run with

1. **Ship the whole slice.** A feature is done when the data, API, UI, and empty states all work.
2. **Name things honestly.** Clear models and APIs beat clever ones at 2 a.m.
3. **Design for the phone first.** Most users arrive on mobile; the layout has to earn its place there.
4. **Measure before optimizing.** Indexes, caching, and pagination where the numbers say so.
5. **Keep the human in control.** AI features suggest and draft; people decide.

## The 2030 update

- [ ] **2027** — Deepen distributed-systems and cloud skills; ship one product with real paying users.
- [ ] **2028** — Lead a small team or a major module end to end, from architecture to release notes.
- [ ] **2029** — Publish reusable .NET + Angular starter kits and write up the lessons in public.
- [ ] **2030** — Run MOATAZ OS as a studio-grade practice from Assiut: products, clients, and open source under one calm system.

## Open the contact dock

<p align="center">
  <a href="https://moatazz.site/"><img alt="Portfolio" src="https://img.shields.io/badge/Open-moatazz.site-0ea5e9?style=for-the-badge" /></a>
  <a href="mailto:moatazmuhammed404@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-moatazmuhammed404%40gmail.com-a855f7?style=for-the-badge" /></a>
  <a href="https://www.linkedin.com/in/moatazxi/"><img alt="LinkedIn" src="https://img.shields.io/badge/Connect-LinkedIn-6366f1?style=for-the-badge" /></a>
</p>

<p align="center">
  <sub>MOATAZ OS 2030 · spatial glass edition · designed and built in Assiut, Egypt · no windows were harmed</sub>
</p>
