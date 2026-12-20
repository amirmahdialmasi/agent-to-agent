/** Response shapes mirroring the backend Pydantic schemas (M1). */

export interface HealthResponse {
  status: "ok" | "error"
  service: string
  version: string
  timestamp: string
}

export interface DatabaseHealthResponse {
  status: "ok" | "error"
  database: string
  tables: string[]
  timestamp: string
}

export interface InfoResponse {
  service: string
  version: string
  environment: string
  api_prefix: string
  milestone: string
  capabilities: string[]
}
