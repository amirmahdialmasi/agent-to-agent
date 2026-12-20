import { useState, type ReactNode } from "react"
import {
  Activity,
  Bug,
  ClipboardList,
  FolderKanban,
  LayoutDashboard,
  Menu,
  PackageCheck,
  PlusCircle,
  Settings,
} from "lucide-react"

import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { cn } from "@/lib/utils"

export type PageId =
  | "dashboard"
  | "new-task"
  | "planning"
  | "execution"
  | "debugging"
  | "delivery"
  | "settings"

interface NavItem {
  id: PageId
  label: string
  icon: typeof LayoutDashboard
  milestone: string
  available: boolean
}

const NAV_ITEMS: NavItem[] = [
  { id: "dashboard", label: "Dashboard", icon: LayoutDashboard, milestone: "M1", available: true },
  { id: "new-task", label: "New Development Task", icon: PlusCircle, milestone: "M3", available: false },
  { id: "planning", label: "Implementation Plan", icon: ClipboardList, milestone: "M4", available: false },
  { id: "execution", label: "Live Execution", icon: Activity, milestone: "M5", available: false },
  { id: "debugging", label: "Debugging History", icon: Bug, milestone: "M6", available: false },
  { id: "delivery", label: "Delivery Report", icon: PackageCheck, milestone: "M7", available: false },
  { id: "settings", label: "Settings", icon: Settings, milestone: "M1", available: true },
]

interface AppShellProps {
  current: PageId
  onNavigate: (page: PageId) => void
  children: ReactNode
}

export function AppShell({ current, onNavigate, children }: AppShellProps) {
  const [sidebarOpen, setSidebarOpen] = useState(false)
  const active = NAV_ITEMS.find((item) => item.id === current)

  return (
    <div className="min-h-screen bg-background">
      <header className="flex h-14 items-center gap-3 border-b px-4 lg:hidden">
        <Button
          variant="ghost"
          size="icon"
          aria-label="Toggle navigation"
          onClick={() => setSidebarOpen((open) => !open)}
        >
          <Menu />
        </Button>
        <span className="font-semibold">AI Coding Orchestrator</span>
        <Badge variant="outline" className="ml-auto">M1</Badge>
      </header>

      <div className="flex">
        <aside
          className={cn(
            "w-64 shrink-0 border-r bg-card/40 p-4 lg:sticky lg:top-0 lg:h-screen",
            sidebarOpen ? "block" : "hidden lg:block",
          )}
        >
          <div className="mb-8 flex items-center gap-2 px-2">
            <FolderKanban className="size-5 text-primary" aria-hidden="true" />
            <div>
              <p className="text-sm font-semibold leading-tight">AI Coding Orchestrator</p>
              <p className="text-xs text-muted-foreground">Foundation · M1</p>
            </div>
          </div>

          <nav aria-label="Main navigation" className="space-y-1">
            {NAV_ITEMS.map((item) => {
              const Icon = item.icon
              return (
                <button
                  key={item.id}
                  type="button"
                  onClick={() => {
                    onNavigate(item.id)
                    setSidebarOpen(false)
                  }}
                  aria-current={item.id === current ? "page" : undefined}
                  className={cn(
                    "flex w-full items-center gap-3 rounded-md px-3 py-2 text-sm transition-colors",
                    "hover:bg-accent hover:text-accent-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:ring-ring",
                    item.id === current
                      ? "bg-accent font-medium text-accent-foreground"
                      : "text-muted-foreground",
                  )}
                >
                  <Icon className="size-4 shrink-0" aria-hidden="true" />
                  <span className="truncate">{item.label}</span>
                  {!item.available && (
                    <span className="ml-auto text-[10px] text-muted-foreground">
                      {item.milestone}
                    </span>
                  )}
                </button>
              )
            })}
          </nav>
        </aside>

        <main className="min-w-0 flex-1">
          <div className="border-b px-6 py-4">
            <h1 className="text-xl font-semibold">{active?.label}</h1>
            <p className="text-sm text-muted-foreground">
              {active?.available
                ? "Available in the current milestone"
                : `Planned for milestone ${active?.milestone}`}
            </p>
          </div>
          <div className="p-6">{children}</div>
        </main>
      </div>
    </div>
  )
}
