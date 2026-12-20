import { useCallback, useEffect, useState } from "react"

import { ApiError, api } from "@/services/api"
import type {
  DatabaseHealthResponse,
  HealthResponse,
  InfoResponse,
} from "@/types/api"

export interface BackendStatus {
  health: HealthResponse | null
  database: DatabaseHealthResponse | null
  info: InfoResponse | null
  loading: boolean
  error: string | null
  refresh: () => Promise<void>
}

/**
 * Fetches backend state on mount and on explicit refresh only.
 * No background polling: state changes will use streaming in later milestones.
 */
export function useBackendStatus(): BackendStatus {
  const [health, setHealth] = useState<HealthResponse | null>(null)
  const [database, setDatabase] = useState<DatabaseHealthResponse | null>(null)
  const [info, setInfo] = useState<InfoResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  const refresh = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const [healthResult, databaseResult, infoResult] = await Promise.all([
        api.getHealth(),
        api.getDatabaseHealth(),
        api.getInfo(),
      ])
      setHealth(healthResult)
      setDatabase(databaseResult)
      setInfo(infoResult)
    } catch (cause) {
      setError(
        cause instanceof ApiError
          ? cause.message
          : "Unexpected error while contacting the backend.",
      )
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    void refresh()
  }, [refresh])

  return { health, database, info, loading, error, refresh }
}
