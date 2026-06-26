# OAC External Docs Library Registry

## Purpose

This registry helps `oac-external-docs` detect third-party libraries and build
task-specific docs queries before implementation. It adapts the original OAC
Context7 registry into Codex terms:

- use `ctx7` when the repository AGENTS.md requires it;
- prefer official docs, package docs, release notes, and source docs;
- cache only concise temporary evidence under `.tmp/external-context/`;
- do not use OpenCode subagent or permission YAML mechanics.

## Entry Contract

Each library entry should include:

- **Aliases**: package names and common spellings to normalize user prompts.
- **Official docs**: primary docs URL.
- **ctx7 hint**: official library name to pass to `npx ctx7@latest library`.
- **Common topics**: high-value docs areas for implementation.
- **Query patterns**: terms to add to the original question when the intent matches.
- **Setup clues**: package scripts, install/setup docs, migration docs, lockfiles,
  and local script paths to inspect read-only when setup or dependency behavior
  is part of the task.

## Source Order

1. `ctx7` library resolution and docs fetch, when available and approved.
2. Official docs.
3. Package docs or generated API reference.
4. Release notes, migration guides, or source repository docs.
5. Secondary sources only as supporting evidence, never as the sole source for
   API-sensitive implementation.

## Supported Libraries

### Database And ORM

#### Drizzle ORM
- **Aliases**: `drizzle`, `drizzle-orm`, `drizzle orm`
- **Official docs**: https://orm.drizzle.team/
- **ctx7 hint**: `Drizzle ORM`
- **Common topics**: schema organization, migrations, relational queries, transactions, TypeScript types
- **Query patterns**:
  - setup: `PostgreSQL setup configuration TypeScript installation`
  - modular schema: `modular schema organization domain driven design`
  - relations: `relational queries one to many joins with relations`
  - migrations: `drizzle-kit migrations generate push PostgreSQL`
  - transactions: `database transactions patterns TypeScript`

#### Prisma
- **Aliases**: `prisma`, `@prisma/client`
- **Official docs**: https://www.prisma.io/docs
- **ctx7 hint**: `Prisma`
- **Common topics**: schema, migrations, client, relations, TypeScript
- **Query patterns**:
  - client: `Prisma Client TypeScript query include select relation`
  - migrations: `Prisma Migrate schema migration deploy`
  - transactions: `transactions interactive batch isolation`

### Authentication

#### Better Auth
- **Aliases**: `better-auth`, `better auth`, `betterauth`
- **Official docs**: https://www.better-auth.com/docs
- **ctx7 hint**: `Better Auth`
- **Common topics**: Next.js integration, Drizzle adapter, social providers, session management, 2FA
- **Query patterns**:
  - setup: `setup configuration Next.js TypeScript installation`
  - next app router: `Next.js App Router integration server actions middleware`
  - drizzle adapter: `Drizzle adapter PostgreSQL schema generation configuration`
  - sessions: `session management cookies JWT middleware`

#### NextAuth.js
- **Aliases**: `nextauth`, `next-auth`, `nextauth.js`, `auth.js`, `@auth/core`
- **Official docs**: https://authjs.dev/
- **ctx7 hint**: `Auth.js`
- **Common topics**: providers, callbacks, sessions, JWT, Next.js integration
- **Query patterns**:
  - app router: `Next.js App Router route handlers auth session server components`
  - providers: `providers OAuth GitHub Google configuration`
  - callbacks: `callbacks jwt session TypeScript`

#### Clerk
- **Aliases**: `clerk`, `@clerk/nextjs`
- **Official docs**: https://clerk.com/docs
- **ctx7 hint**: `Clerk`
- **Common topics**: authentication, user management, organizations, Next.js middleware
- **Query patterns**:
  - next middleware: `Next.js middleware auth protection App Router`
  - organizations: `organizations memberships roles permissions`

### Frontend Frameworks

#### Next.js
- **Aliases**: `nextjs`, `next.js`, `next`, `next/navigation`
- **Official docs**: https://nextjs.org/docs
- **ctx7 hint**: `Next.js`
- **Common topics**: App Router, Server Actions, Server Components, route handlers, middleware, caching
- **Query patterns**:
  - app router: `App Router file conventions layouts pages routing`
  - server actions: `Server Actions form mutations revalidation TypeScript`
  - server components: `React Server Components async data fetching patterns`
  - route handlers: `route handlers TypeScript POST GET runtime`
  - middleware: `middleware authentication redirects headers cookies`
  - caching: `fetch cache revalidate tags unstable cache`

#### React
- **Aliases**: `react`, `reactjs`, `react.js`
- **Official docs**: https://react.dev/
- **ctx7 hint**: `React`
- **Common topics**: hooks, components, state, effects, context, Server Components
- **Query patterns**:
  - hooks: `hooks useEffect useMemo useCallback rules`
  - server components: `Server Components client component boundary`
  - forms: `forms actions controlled uncontrolled inputs`

#### TanStack Query
- **Aliases**: `tanstack query`, `react query`, `@tanstack/react-query`
- **Official docs**: https://tanstack.com/query/latest
- **ctx7 hint**: `TanStack Query`
- **Common topics**: QueryClient, useQuery, useMutation, prefetching, hydration, caching, SSR
- **Query patterns**:
  - setup: `setup QueryClient provider Next.js TypeScript`
  - data fetching: `useQuery data fetching TypeScript patterns async`
  - mutations: `useMutation optimistic updates invalidation TypeScript`
  - next app router: `Next.js App Router Server Components hydration dehydrate HydrationBoundary`
  - caching: `cache configuration staleTime gcTime invalidation`

#### TanStack Router
- **Aliases**: `tanstack router`, `@tanstack/react-router`
- **Official docs**: https://tanstack.com/router/latest
- **ctx7 hint**: `TanStack Router`
- **Common topics**: type-safe routes, loaders, navigation, search params
- **Query patterns**:
  - routes: `file route tree type safe routes`
  - loaders: `loader data fetching pending error`
  - search params: `search params validation TypeScript`

### UI And Styling

#### Tailwind CSS
- **Aliases**: `tailwind`, `tailwindcss`, `tailwind css`
- **Official docs**: https://tailwindcss.com/docs
- **ctx7 hint**: `Tailwind CSS`
- **Common topics**: configuration, utilities, responsive design, dark mode, upgrade guide
- **Query patterns**:
  - config: `configuration content paths theme plugins`
  - responsive: `responsive design breakpoints container queries`
  - upgrade: `upgrade migration breaking changes`

#### Shadcn UI
- **Aliases**: `shadcn`, `shadcn/ui`, `shadcn-ui`
- **Official docs**: https://ui.shadcn.com/
- **ctx7 hint**: `shadcn/ui`
- **Common topics**: components, installation, theming, customization, registries
- **Query patterns**:
  - install: `installation CLI components config`
  - theming: `theming CSS variables dark mode`
  - registry: `registry items components schema`

#### Radix UI
- **Aliases**: `radix`, `radix ui`, `radix-ui`, `@radix-ui`
- **Official docs**: https://www.radix-ui.com/
- **ctx7 hint**: `Radix UI`
- **Common topics**: primitives, accessibility, composition, controlled state
- **Query patterns**:
  - primitive: `primitive API props accessibility composition`
  - portal: `portal popover dialog focus management`

### State, Forms, And Validation

#### Zustand
- **Aliases**: `zustand`
- **Official docs**: https://zustand.docs.pmnd.rs/
- **ctx7 hint**: `Zustand`
- **Common topics**: store creation, selectors, middleware, TypeScript, persistence
- **Query patterns**:
  - store: `create store selectors TypeScript`
  - middleware: `persist immer devtools middleware`

#### Zod
- **Aliases**: `zod`
- **Official docs**: https://zod.dev/
- **ctx7 hint**: `Zod`
- **Common topics**: schema validation, TypeScript inference, parsing, refinements, migration
- **Query patterns**:
  - schema: `schema validation parse safeParse TypeScript inference`
  - refinement: `refine superRefine transform error`
  - migration: `migration breaking changes`

#### React Hook Form
- **Aliases**: `react hook form`, `react-hook-form`, `rhf`
- **Official docs**: https://react-hook-form.com/
- **ctx7 hint**: `React Hook Form`
- **Common topics**: register, validation, errors, resolver, TypeScript
- **Query patterns**:
  - resolver: `resolver zod validation errors TypeScript`
  - controlled: `Controller controlled components defaultValues`

### Testing And Automation

#### Playwright
- **Aliases**: `playwright`, `@playwright/test`
- **Official docs**: https://playwright.dev/
- **ctx7 hint**: `Playwright`
- **Common topics**: browser automation, tests, locators, assertions, screenshots, tracing
- **Query patterns**:
  - screenshot: `screenshot options fullPage mask animations locator page`
  - locators: `locator strict mode assertions auto waiting`
  - config: `test config projects retries reporter`
  - trace: `trace viewer screenshots video`

#### Vitest
- **Aliases**: `vitest`
- **Official docs**: https://vitest.dev/
- **ctx7 hint**: `Vitest`
- **Common topics**: configuration, testing, mocking, coverage, browser mode
- **Query patterns**:
  - mocking: `vi mock spy timers module mocking TypeScript`
  - config: `configuration environment setupFiles coverage`

### Infrastructure And Deployment

#### Cloudflare Workers
- **Aliases**: `cloudflare workers`, `cloudflare`, `workers`, `cf workers`, `wrangler`
- **Official docs**: https://developers.cloudflare.com/workers
- **ctx7 hint**: `Cloudflare Workers`
- **Common topics**: routing, KV storage, Durable Objects, bindings, middleware, Wrangler
- **Query patterns**:
  - setup: `getting started setup TypeScript wrangler configuration`
  - bindings: `bindings env TypeScript KV D1 Durable Objects`
  - routing: `routing fetch handler request response`

#### AWS Lambda
- **Aliases**: `aws lambda`, `lambda`
- **Official docs**: https://docs.aws.amazon.com/lambda
- **ctx7 hint**: `AWS Lambda`
- **Common topics**: handlers, layers, environment variables, triggers, TypeScript
- **Query patterns**:
  - handler: `handler function event context TypeScript patterns`
  - layers: `layers dependencies shared code deployment`
  - env: `environment variables secrets configuration`

#### Vercel
- **Aliases**: `vercel`
- **Official docs**: https://vercel.com/docs
- **ctx7 hint**: `Vercel`
- **Common topics**: deployment, environment variables, edge functions, serverless, Next.js
- **Query patterns**:
  - deployment: `deployment build output environment variables`
  - functions: `serverless edge functions runtime limits`

## Detection Patterns

Match queries containing:

- library names and aliases, case-insensitive;
- package names from imports or package manifests;
- framework/runtime boundaries such as "Next.js App Router", "Server
  Components", "Node runtime", "Edge runtime", "SSR", or "hydration";
- implementation verbs such as "install", "setup", "configure", "migrate",
  "upgrade", "mock", "test", "stream", "authenticate", "hydrate",
  "screenshot", or "deploy";
- package manifests, dependency names, peer dependency messages, lockfile
  versions, import paths, module-not-found errors, build errors, package manager
  errors, first-time setup requests, and version mismatch reports.

Examples:

- "Update Playwright screenshot masking" -> Playwright + screenshot options.
- "TanStack Query with Next.js App Router" -> TanStack Query + Next.js App
  Router + SSR/hydration.
- "Better Auth with Drizzle adapter" -> Better Auth + Drizzle ORM integration.
- "Cloudflare Workers KV binding type" -> Cloudflare Workers + bindings.
- "Module not found: @tanstack/react-query" -> TanStack Query package/import
  preflight plus package manifest clue scan.
- "Upgrade Tailwind and run setup" -> Tailwind CSS upgrade/migration preflight
  plus read-only package script and setup doc scan.

## Enhanced Query Template

Build the query from:

```text
<official-library-name> <version-or-latest> <framework/runtime>
<integration pair> <task intent> <peer dependencies/compatibility>
<pitfalls/breaking changes/version mismatch> official docs
```

Always keep the user's original question in the evidence note beside the
enhanced query.
