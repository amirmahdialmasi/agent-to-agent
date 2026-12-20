import type {
  DatabaseHealthResponse,
  HealthResponse,
  InfoResponse,
} from "@/types/api"

/**
 * Backend base URL. In development `/api` is proxied to FastAPI by Vite.
 * Override with VITE_API_BASE_URL when the frontend is served separately.
 */
const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL ?? "/api"
).replace(/\/$/, "")

export class ApiError extends Error {
  readonly status: number

  constructor(message: string, status: number) {
    super(message)
    this.name = "ApiError"
    this.status = status
  }
}

async function getJson<T>(path: string): Promise<T> {
  const url = `${API_BASE_URL}${path}`
  let response: Response

  try {
    response = await fetch(url, { headers: { Accept: "application/json" } })
  } catch {
    throw new ApiError(`Unable to reach the backend at ${url}.`, 0)
  }

  if (!response.ok) {
    let detail = response.statusText || `HTTP ${response.status}`
    try {
      const body: unknown = await response.json()
      if (
        typeof body === "object" &&
        body !== null &&
        "detail" in body &&
        typeof body.detail === "string"
      ) {
        detail = body.detail
      }
    } catch {
      // Non-JSON error body: keep the HTTP status text.
    }
    throw new ApiError(detail, response.status)
  }

  return (await response.json()) as T
}

export const api = {
  getHealth: () => getJson<HealthResponse>("/health"),
  getDatabaseHealth: () => getJson<DatabaseHealthResponse>("/health/database"),
  getInfo: () => getJson<InfoResponse>("/info"),
}
