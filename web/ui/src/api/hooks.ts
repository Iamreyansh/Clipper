import { useQuery, useQueryClient } from "@tanstack/react-query";
import { useEffect, useRef } from "react";
import { api, type StatusPayload, type SyncPayload } from "./client";

export function useStatus(enabled = true) {
  return useQuery({
    queryKey: ["status"],
    queryFn: () => api<StatusPayload>("/api/status"),
    enabled,
    refetchInterval: 15_000,
    staleTime: 5_000,
  });
}

export function useMe() {
  return useQuery({
    queryKey: ["auth-me"],
    queryFn: () => api<{ user: StatusPayload["user"] }>("/api/auth/me"),
    staleTime: 30_000,
    retry: false,
  });
}

export function usePublicConfig() {
  return useQuery({
    queryKey: ["public"],
    queryFn: () => api<{ google: boolean; mail: boolean; verify_email: boolean }>("/api/public"),
    staleTime: 60_000,
  });
}

export function useSync(enabled = true) {
  const qc = useQueryClient();
  const version = useRef(0);

  const q = useQuery({
    queryKey: ["sync"],
    queryFn: async () => {
      const data = await api<SyncPayload>(`/api/sync?v=${version.current}`);
      if (typeof data.v === "number") version.current = data.v;
      if (data.ai) {
        qc.setQueryData<StatusPayload>(["status"], (old) => (old ? { ...old, ai: data.ai } : old));
      }
      if (typeof data.unread === "number") {
        qc.setQueryData<StatusPayload>(["status"], (old) => (old ? { ...old, unread: data.unread } : old));
      }
      return data;
    },
    enabled,
    refetchInterval: (query) => {
      if (typeof document !== "undefined" && document.hidden) return 20_000;
      const jobs = query.state.data?.jobs ?? [];
      const busy = jobs.some(
        (j) => j.status === "queued" || j.status === "running" || (j.clips || []).some((c) => c.status === "queued" || c.status === "rendering"),
      );
      return busy ? 1_500 : 4_000;
    },
  });

  useEffect(() => {
    const kick = () => {
      if (!document.hidden) void q.refetch();
    };
    document.addEventListener("visibilitychange", kick);
    window.addEventListener("focus", kick);
    return () => {
      document.removeEventListener("visibilitychange", kick);
      window.removeEventListener("focus", kick);
    };
  }, [q]);

  return q;
}
