import { CheckCircle2, Database, RefreshCw, Server, TriangleAlert } from "lucide-react"

import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"
import { Skeleton } from "@/components/ui/skeleton"
import type { BackendStatus } from "@/hooks/use-backend-status"

export function Dashboard({ status }: { status: BackendStatus }) {
  const { health, database, info, loading, error, refresh } = status
  const healthy = health?.status === "ok" && database?.status === "ok"

  return (
    <div className="mx-auto max-w-5xl space-y-6">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h2 className="text-2xl font-semibold tracking-tight">System overview</h2>
          <p className="text-sm text-muted-foreground">
            Foundation services are running. Coding workflows arrive in later milestones.
          </p>
        </div>
        <Button variant="outline" onClick={() => void refresh()} disabled={loading}>
          <RefreshCw className={loading ? "animate-spin" : ""} aria-hidden="true" />
          Refresh status
        </Button>
      </div>

      {error && (
        <Card className="border-destructive/50">
          <CardHeader className="flex-row items-center gap-3 space-y-0">
            <TriangleAlert className="size-5 text-destructive" aria-hidden="true" />
            <div>
              <CardTitle>Backend unreachable</CardTitle>
              <CardDescription>{error}</CardDescription>
            </div>
          </CardHeader>
        </Card>
      )}

      <div className="grid gap-4 md:grid-cols-3">
        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="flex items-center gap-2 text-sm font-medium">
              <Server className="size-4 text-muted-foreground" aria-hidden="true" />
              Backend API
            </CardTitle>
            <CardDescription>GET /api/health</CardDescription>
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-6 w-24" />
            ) : health ? (
              <div className="flex items-center gap-2">
                <Badge variant={health.status === "ok" ? "default" : "destructive"}>
                  {health.status === "ok" ? "Healthy" : "Degraded"}
                </Badge>
                <span className="text-xs text-muted-foreground">v{health.version}</span>
              </div>
            ) : (
              <span className="text-sm text-muted-foreground">No response</span>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="flex items-center gap-2 text-sm font-medium">
              <Database className="size-4 text-muted-foreground" aria-hidden="true" />
              SQLite database
            </CardTitle>
            <CardDescription>GET /api/health/database</CardDescription>
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-6 w-24" />
            ) : database ? (
              <div className="space-y-2">
                <Badge variant={database.status === "ok" ? "default" : "destructive"}>
                  {database.status === "ok" ? "Connected" : "Unavailable"}
                </Badge>
                <p className="text-xs text-muted-foreground">
                  {database.database} · {database.tables.join(", ") || "no tables"}
                </p>
              </div>
            ) : (
              <span className="text-sm text-muted-foreground">No response</span>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="flex items-center gap-2 text-sm font-medium">
              <CheckCircle2 className="size-4 text-muted-foreground" aria-hidden="true" />
              Overall status
            </CardTitle>
            <CardDescription>Combined readiness</CardDescription>
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-6 w-24" />
            ) : (
              <Badge variant={healthy && !error ? "default" : "destructive"}>
                {healthy && !error ? "Ready" : "Not ready"}
              </Badge>
            )}
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Milestone 1 — Foundation</CardTitle>
          <CardDescription>
            {info
              ? `${info.service} · ${info.environment} · API ${info.api_prefix}`
              : "Application information unavailable."}
          </CardDescription>
        </CardHeader>
        <CardContent>
          <ul className="list-inside list-disc space-y-1 text-sm text-muted-foreground">
            <li>FastAPI backend with configuration and SQLite persistence</li>
            <li>React, TypeScript, Vite, Tailwind CSS and shadcn/ui frontend</li>
            <li>Verified frontend-to-backend communication via REST</li>
            <li>Automated backend tests and frontend type/build checks</li>
          </ul>
        </CardContent>
      </Card>
    </div>
  )
}
