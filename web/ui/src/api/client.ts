export class ApiError extends Error {
  status: number;
  detail: unknown;
  constructor(status: number, detail: unknown) {
    super(typeof detail === "string" ? detail : "Something went wrong. Try again.");
    this.status = status;
    this.detail = detail;
  }
}

export async function api<T = unknown>(path: string, opt?: RequestInit): Promise<T> {
  const r = await fetch(path, opt);
  const data = await r.json().catch(() => ({}));
  if (!r.ok) {
    const detail = (data as { detail?: unknown }).detail ?? r.statusText;
    throw new ApiError(r.status, typeof detail === "string" ? detail : "Something went wrong. Try again.");
  }
  return data as T;
}

export const send = <T = unknown>(path: string, body?: unknown, method = "POST") =>
  api<T>(path, {
    method,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body ?? {}),
  });

export type StatusPayload = {
  user?: {
    id: string;
    email?: string;
    name?: string;
    is_admin?: boolean;
    verified?: boolean;
  } | null;
  ai?: { ready?: boolean; provider?: string; problem?: string; today_calls?: number };
  disk_full?: boolean;
  ffmpeg?: boolean;
  accounts?: boolean;
  connect?: Record<string, boolean>;
  unread?: number;
  update?: { available?: boolean; version?: string };
  tour?: boolean;
  speech?: Record<string, { label: string; state: string; size_mb: number }>;
  styles?: Record<string, unknown>;
  layouts?: Record<string, unknown>;
  posting?: boolean;
};

export type SyncPayload = {
  v?: number;
  jobs?: Job[];
  creators?: Creator[];
  accounts?: Account[];
  ai?: StatusPayload["ai"];
  unread?: number;
};

export type Creator = {
  id: string;
  name: string;
  channel?: string;
  channels?: Record<string, string>;
  profiles?: Record<string, { live?: boolean; channel?: string; pic?: string; at?: number; name?: string }>;
  profile?: { pic?: string; at?: number };
  lang?: string;
  style?: string;
  [key: string]: unknown;
};

export type Job = {
  id: string;
  creator_id?: string;
  title?: string;
  status: string;
  progress?: number;
  clips?: Clip[];
  live?: boolean;
  url?: string;
  error?: string;
  [key: string]: unknown;
};

export type Clip = {
  id: string;
  status: string;
  title?: string;
  hook?: string;
  score?: number;
  start?: number;
  end?: number;
  [key: string]: unknown;
};

export type Account = {
  id: string;
  platform: string;
  name?: string;
  [key: string]: unknown;
};

export const boot = () =>
  window.__SAWPD__ ?? {
    site: typeof location !== "undefined" ? location.origin : "",
    legalName: "SAWPD",
    contact: "",
    law: "the laws of the country where SAWPD's operator is established",
  };
