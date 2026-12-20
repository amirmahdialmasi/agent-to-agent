import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Skeleton } from "@/components/ui/skeleton"
import type { BackendStatus } from "@/hooks/use-backend-status"

function Row({ label, value }: { label: string; value: string }) {
  return (
    <div className="flex items-center justify-between gap-4 border-b py-2 last:border-0">
      <span className="text-sm text-muted-foreground">{label}</span>
      <span className="break-all text-sm font-medium">{value}</span>
    </div>
  )
}

export function Settings({ status }: { status: BackendStatus }) {
  const { info, loading, error } = status

  return (
    <div className="mx-auto max-w-3xl space-y-4">
      <Card>
        <CardHeader>
          <CardTitle>Backend configuration</CardTitle>
          <CardDescription>
            Read-only values reported by the backend. Secrets are never sent to the frontend.
          </CardDescription>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="space-y-3">
              <Skeleton className="h-5 w-full" />
              <Skeleton className="h-5 w-full" />
              <Skeleton className="h-5 w-full" />
            </div>
          ) : info ? (
            <div>
              <Row label="Service" value={info.service} />
              <Row label="Version" value={info.version} />
              <Row label="Environment" value={info.environment} />
              <Row label="API prefix" value={info.api_prefix} />
              <Row label="Milestone" value={info.milestone} />
              <Row label="Capabilities" value={info.capabilities.join(", ")} />
            </div>
          ) : (
            <p className="text-sm text-destructive">{error ?? "No information available."}</p>
          )}
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle>Planned configuration</CardTitle>
          <CardDescription>Introduced with the OpenCode integration in M2.</CardDescription>
        </CardHeader>
        <CardContent className="text-sm text-muted-foreground">
          Model and provider selection (initial preferred model: hy4-flash-free) will be
          configurable after the model identifier is verified against the running OpenCode
          server. No OpenCode settings are exposed or assumed in M1.
        </CardContent>
      </Card>
    </div>
  )
}
