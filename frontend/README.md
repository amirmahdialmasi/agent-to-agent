# Frontend (M1 — Foundation)

React + TypeScript + Vite application with Tailwind CSS and shadcn/ui.

## Scope

- Dark-by-default, responsive application shell with sidebar navigation.
- Typed REST client (`src/services/api.ts`) for the three M1 backend endpoints.
- Dashboard showing live backend/database health and application information.
- Read-only settings view; workflow pages are honest placeholders for later milestones.
- No direct communication with OpenCode and no simulated workflow data.

## Commands

```powershell
npm install
npm run dev        # http://localhost:5173
npm run typecheck
npm run build
```

The dev server proxies `/api` to `http://localhost:8000`. Set `VITE_API_BASE_URL`
when the backend is hosted elsewhere.

## shadcn/ui

`components.json` is configured for the "new-york" style with CSS variables.
Components are checked in under `src/components/ui/` (Button, Card, Badge,
Skeleton); additional shadcn components can be added with the CLI from this
directory, e.g. `npx shadcn@latest add dialog`.
