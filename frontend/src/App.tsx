import { useState } from "react"

import { AppShell, type PageId } from "@/components/layout/app-shell"
import { useBackendStatus } from "@/hooks/use-backend-status"
import { ComingSoon } from "@/pages/coming-soon"
import { Dashboard } from "@/pages/dashboard"
import { Settings } from "@/pages/settings"

export default function App() {
  const [page, setPage] = useState<PageId>("dashboard")
  const status = useBackendStatus()

  return (
    <AppShell current={page} onNavigate={setPage}>
      {page === "dashboard" && <Dashboard status={status} />}
      {page === "settings" && <Settings status={status} />}
      {page !== "dashboard" && page !== "settings" && <ComingSoon page={page} />}
    </AppShell>
  )
}
