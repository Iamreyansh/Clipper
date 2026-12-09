import { NavLink, Outlet, useLocation, useNavigate } from "react-router-dom";
import { useEffect, useMemo, useState } from "react";
import { useStatus, useSync } from "@/api/hooks";
import { Icon, paths } from "@/lib/icons";
import { ToastProvider } from "@/components/Toast";
import { DialogProvider } from "@/components/Dialog";
import { send } from "@/api/client";

const NAV = [
  { to: "/app", end: true, icon: "stage", label: "Stage" },
  { to: "/app/live", icon: "users", label: "Creators" },
  { to: "/app/campaigns", icon: "deal", label: "Deals" },
  { to: "/app/analytics", icon: "chart", label: "Analytics" },
  { to: "/app/schedule", icon: "calendar", label: "Calendar" },
] as const;

export function AppLayout() {
  const { data: status, isLoading } = useStatus(true);
  const sync = useSync(true);
  const loc = useLocation();
  const nav = useNavigate();
  const [bellOpen, setBellOpen] = useState(false);
  const [acctOpen, setAcctOpen] = useState(false);
  const [notices, setNotices] = useState<{ id: string; title: string; body?: string; link?: string; t: number }[]>([]);

  useEffect(() => {
    document.title = "SAWPD";
    document.documentElement.style.colorScheme = "dark";
    return () => {
      document.documentElement.style.colorScheme = "";
    };
  }, []);

  useEffect(() => {
    if (!isLoading && status && !status.user) nav("/login?next=" + encodeURIComponent(loc.pathname));
  }, [status, isLoading, nav, loc.pathname]);

  const title = useMemo(() => {
    const p = loc.pathname;
    if (p.startsWith("/app/creators/")) return "Creator";
    if (p.startsWith("/app/live")) return "Creators";
    if (p.startsWith("/app/campaigns")) return "Deals";
    if (p.startsWith("/app/analytics")) return "Analytics";
    if (p.startsWith("/app/schedule")) return "Calendar";
    if (p.startsWith("/app/ai")) return "AI";
    if (p.startsWith("/app/styles")) return "Looks";
    if (p.startsWith("/app/settings")) return "Setup";
    if (p.startsWith("/app/updates")) return "What's new";
    return "Stage";
  }, [loc.pathname]);

  const openBell = async () => {
    setAcctOpen(false);
    setBellOpen((v) => !v);
    if (!bellOpen) {
      try {
        const d = await fetch("/api/notifications").then((r) => r.json());
        setNotices(d.items || d || []);
      } catch {
        setNotices([]);
      }
    }
  };

  const jobs = sync.data?.jobs ?? [];
  const creators = sync.data?.creators ?? [];
  const liveCount = creators.filter((c) => Object.values(c.profiles || {}).some((p) => p.live)).length;

  if (isLoading || !status?.user) {
    return (
      <div className="font-app grid min-h-screen place-items-center bg-app-bg text-app-dim">
        Loading SAWPD…
      </div>
    );
  }

  return (
    <ToastProvider>
      <DialogProvider>
        <div className="font-app min-h-screen bg-app-bg text-app-text">
          <div className="mx-auto flex min-h-screen max-w-[1400px]">
            <main className="flex min-w-0 flex-1 flex-col pb-28">
              <header className="sticky top-0 z-30 border-b border-app-line bg-app-bg/90 px-5 py-4 backdrop-blur-md">
                <div className="flex flex-wrap items-end justify-between gap-3">
                  <div>
                    <h1 className="font-display m-0 text-[clamp(28px,3vw,40px)] leading-none tracking-wide text-app-text">{title}</h1>
                    <p className="mt-1 text-sm text-app-dim">
                      {creators.length} creator{creators.length === 1 ? "" : "s"}
                      {liveCount ? ` · ${liveCount} live` : ""} · {jobs.length} video{jobs.length === 1 ? "" : "s"}
                    </p>
                  </div>
                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      className="relative grid h-10 w-10 place-items-center rounded-full border border-app-line-2 bg-app-card text-app-text hover:bg-app-muted"
                      onClick={() => void openBell()}
                      aria-label="Notifications"
                    >
                      <Icon d={paths.bell} />
                      {(status.unread || 0) > 0 && (
                        <span className="absolute -right-0.5 -top-0.5 grid h-4 min-w-4 place-items-center rounded-full bg-app-live px-1 text-[10px] font-bold text-white">
                          {status.unread}
                        </span>
                      )}
                    </button>
                    <button
                      type="button"
                      className="grid h-10 w-10 place-items-center rounded-full border border-app-line-2 bg-app-muted text-sm font-bold uppercase"
                      onClick={() => {
                        setBellOpen(false);
                        setAcctOpen((v) => !v);
                      }}
                      aria-label="Account"
                    >
                      {(status.user.name || status.user.email || "?").slice(0, 1)}
                    </button>
                  </div>
                </div>
                <Banners status={status} />
              </header>

              {(bellOpen || acctOpen) && (
                <div className="fixed inset-0 z-40" onClick={() => { setBellOpen(false); setAcctOpen(false); }} />
              )}
              {bellOpen && (
                <div className="absolute right-5 top-[72px] z-50 w-[min(360px,92vw)] rounded-2xl border border-app-line bg-app-card p-3 shadow-xl">
                  <div className="mb-2 flex items-center justify-between px-1">
                    <b className="text-sm">Notifications</b>
                    <button
                      type="button"
                      className="text-xs font-semibold text-app-dim hover:text-app-text"
                      onClick={() => void send("/api/notifications/read").then(() => setNotices((n) => n.map((x) => x)))}
                    >
                      Mark read
                    </button>
                  </div>
                  <div className="max-h-80 overflow-auto">
                    {notices.length === 0 ? (
                      <p className="px-2 py-6 text-center text-sm text-app-faint">Nothing new.</p>
                    ) : (
                      notices.map((n) => (
                        <button
                          key={n.id}
                          type="button"
                          className="flex w-full gap-2 rounded-xl px-2 py-2.5 text-left hover:bg-app-muted"
                          onClick={() => {
                            setBellOpen(false);
                            if (n.link?.startsWith("/app")) nav(n.link);
                          }}
                        >
                          <span className="min-w-0">
                            <b className="block text-sm">{n.title}</b>
                            {n.body && <span className="block text-xs text-app-dim">{n.body}</span>}
                          </span>
                        </button>
                      ))
                    )}
                  </div>
                </div>
              )}
              {acctOpen && (
                <div className="absolute right-5 top-[72px] z-50 w-56 rounded-2xl border border-app-line bg-app-card p-2 shadow-xl">
                  <div className="border-b border-app-line px-3 py-2">
                    <b className="block text-sm">{status.user.name || "You"}</b>
                    <span className="text-xs text-app-dim">{status.user.email}</span>
                  </div>
                  <NavLink to="/app/settings" className="block rounded-xl px-3 py-2 text-sm hover:bg-app-muted" onClick={() => setAcctOpen(false)}>
                    Setup
                  </NavLink>
                  <NavLink to="/app/ai" className="block rounded-xl px-3 py-2 text-sm hover:bg-app-muted" onClick={() => setAcctOpen(false)}>
                    AI
                  </NavLink>
                  {status.user.is_admin && (
                    <a href="/admin" className="block rounded-xl px-3 py-2 text-sm hover:bg-app-muted">
                      Admin
                    </a>
                  )}
                  <button
                    type="button"
                    className="block w-full rounded-xl px-3 py-2 text-left text-sm text-app-bad hover:bg-app-muted"
                    onClick={() => void send("/api/auth/logout").then(() => nav("/login"))}
                  >
                    Sign out
                  </button>
                </div>
              )}

              <div className="flex-1 px-5 py-5">
                <Outlet context={{ status, sync: sync.data, refetchSync: sync.refetch }} />
              </div>
            </main>
          </div>

          <nav
            className="fixed bottom-4 left-1/2 z-40 flex -translate-x-1/2 items-end gap-1 rounded-[28px] border border-app-line bg-app-card/95 px-2 py-2 shadow-2xl backdrop-blur-md"
            aria-label="Main"
          >
            {NAV.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                end={item.end}
                className={({ isActive }) =>
                  `flex min-w-[64px] flex-col items-center gap-1 rounded-2xl px-3 py-2 text-[11px] font-semibold transition-colors ${
                    isActive ? "bg-app-text text-ink" : "text-app-dim hover:bg-app-muted hover:text-app-text"
                  }`
                }
              >
                <Icon d={paths[item.icon]} size={20} />
                <span>{item.label}</span>
              </NavLink>
            ))}
            <div className="mx-1 h-10 w-px bg-app-line" />
            <NavLink to="/app/styles" className={({ isActive }) => dockFoot(isActive)} title="Looks">
              <Icon d={paths.sliders} size={18} />
            </NavLink>
            <NavLink to="/app/settings" className={({ isActive }) => dockFoot(isActive)} title="Setup">
              <Icon d={paths.cog} size={18} />
            </NavLink>
            <NavLink to="/app/ai" className={({ isActive }) => dockFoot(isActive)} title="AI">
              <Icon d={paths.bolt} size={18} />
            </NavLink>
          </nav>
        </div>
      </DialogProvider>
    </ToastProvider>
  );
}

function dockFoot(active: boolean) {
  return `grid h-11 w-11 place-items-center rounded-2xl transition-colors ${active ? "bg-app-text text-ink" : "text-app-dim hover:bg-app-muted hover:text-app-text"}`;
}

function Banners({ status }: { status: NonNullable<ReturnType<typeof useStatus>["data"]> }) {
  const bars: React.ReactNode[] = [];
  if (status.disk_full) {
    bars.push(
      <div key="disk" className="mt-3 flex flex-wrap items-center gap-3 rounded-xl border border-app-bad/40 bg-[#2a1212] px-3 py-2 text-sm text-app-bad">
        <Icon d={paths.warn} /> The drive is almost full — new videos can't be saved.
      </div>,
    );
  }
  if (status.ai?.ready === false) {
    bars.push(
      <div key="ai" className="mt-3 flex flex-wrap items-center gap-3 rounded-xl border border-app-line bg-app-muted px-3 py-2 text-sm text-app-dim">
        <Icon d={paths.bolt} className="text-app-live" /> Add your AI key so SAWPD can pick clips.{" "}
        <NavLink to="/app/ai" className="font-semibold text-app-text underline">
          Open AI
        </NavLink>
      </div>,
    );
  }
  if (status.ai?.problem && status.user?.is_admin) {
    bars.push(
      <div key="aip" className="mt-3 flex flex-wrap items-center gap-3 rounded-xl border border-app-bad/40 bg-[#2a1212] px-3 py-2 text-sm text-app-bad">
        <Icon d={paths.warn} /> The AI isn't answering. {status.ai.problem}
      </div>,
    );
  }
  return <>{bars}</>;
}
