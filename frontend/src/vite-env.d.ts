/// <reference types="vite/client" />

interface ImportMetaEnv {
  /** Optional absolute backend URL; defaults to the Vite `/api` proxy. */
  readonly VITE_API_BASE_URL?: string
}

interface ImportMeta {
  readonly env: ImportMetaEnv
}
