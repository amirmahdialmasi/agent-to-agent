import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import type { PageId } from "@/components/layout/app-shell"

const MILESTONE: Record<Exclude<PageId, "dashboard" | "settings">, string> = {
  "new-task": "M3",
  planning: "M4",
  execution: "M5",
  debugging: "M6",
  delivery: "M7",
}

export function ComingSoon({ page }: { page: keyof typeof MILESTONE }) {
  return (
    <div className="mx-auto max-w-3xl">
      <Card>
        <CardHeader>
          <CardTitle>Planned for {MILESTONE[page]}</CardTitle>
          <CardDescription>
            This page is intentionally not implemented in M1. Only foundation features
            are available in this milestone.
          </CardDescription>
        </CardHeader>
        <CardContent className="text-sm text-muted-foreground">
          No placeholder data or simulated workflow results are shown.
        </CardContent>
      </Card>
    </div>
  )
}
