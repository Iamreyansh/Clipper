import { FormEvent, useEffect, useState } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { BrandMark } from "@/components/BrandMark";
import { Btn, Field } from "@/components/ui";
import { Icon, paths } from "@/lib/icons";
import { send } from "@/api/client";
import { usePublicConfig } from "@/api/hooks";

export function Auth() {
  const loc = useLocation();
  const nav = useNavigate();
  const up = loc.pathname === "/signup";
  const next = new URLSearchParams(loc.search).get("next");
  const dest = next && /^\/(?![\/\\])[^\\\t\r\n]*$/.test(next) ? next : "/app";
  const { data: pub } = usePublicConfig();

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [err, setErr] = useState("");
  const [busy, setBusy] = useState(false);
  const [confirm, setConfirm] = useState("");
  const [note, setNote] = useState("");

  useEffect(() => {
    document.title = up ? "Create your SAWPD account" : "Sign in to SAWPD";
    const qs = new URLSearchParams(loc.search);
    if (qs.get("error") === "google") setErr("Google sign-in didn't finish. Try again, or use your email.");
    if (qs.get("verify_error")) setErr(qs.get("verify_error") || "");
    if (qs.get("confirm")) setErr("Confirm your email first. Sign in and we'll send you a new link.");
    if (qs.get("verified")) setNote("Email confirmed. Sign in to start clipping.");
  }, [up, loc.search]);

  const onSubmit = async (e: FormEvent) => {
    e.preventDefault();
    setErr("");
    if (!email.trim() || !password) {
      setErr("Enter your email and password.");
      return;
    }
    setBusy(true);
    try {
      const d = await send<{ confirm?: boolean; email?: string }>(
        up ? "/api/auth/signup" : "/api/auth/login",
        { email: email.trim(), password, name: name.trim() },
      );
      if (d.confirm) {
        setConfirm(d.email || email.trim());
        return;
      }
      nav(dest);
    } catch (ex) {
      setErr(ex instanceof Error ? ex.message : "Something went wrong.");
      setBusy(false);
    }
  };

  const year = new Date().getFullYear();

  if (confirm) {
    return (
      <Shell year={year}>
        <div className="text-center">
          <div className="mx-auto mb-4 grid h-16 w-16 place-items-center rounded-[20px] border-[3px] border-ink bg-green text-ink">
            <Icon d={paths.link} size={28} />
          </div>
          <h2 className="font-display text-[clamp(34px,4vw,44px)] leading-[0.95] text-ink">Confirm your email</h2>
          <p className="mt-2 font-medium text-[#4A5248]">
            We sent a link to <b className="text-ink">{confirm}</b>.
          </p>
          <p className="mt-1 font-medium text-[#4A5248]">Open it and press the link, then come back here and sign in.</p>
          <p className="mt-3.5 text-[13px] font-medium text-[#7A8478]">
            Nothing there? Check spam. · <Link to="/login" className="font-bold text-gum no-underline">Back to sign in</Link>
          </p>
        </div>
      </Shell>
    );
  }

  return (
    <Shell year={year}>
      <span className="absolute -top-3.5 right-[22px] z-[2] rotate-6 rounded-full border-2 border-ink bg-lemon px-3 py-1.5 text-[11px] font-extrabold uppercase tracking-wider">
        {up ? "New" : "Back"}
      </span>
      <h2 className="font-display text-[clamp(34px,4vw,44px)] leading-[0.95] text-ink">
        {up ? "Create your account" : "Welcome back"}
      </h2>
      <p className="mb-[26px] mt-2.5 text-[15px] font-medium text-[#4A5248]">
        {up ? "Start clipping in a couple of minutes." : "Sign in to get back to your clips."}
      </p>

      <a
        href={`/auth/google/start?next=${encodeURIComponent(dest)}`}
        className="flex h-12 w-full items-center justify-center gap-2 rounded-full border-2 border-ink bg-cream text-[15px] font-bold text-ink no-underline transition-colors hover:bg-ink hover:text-cream"
        onClick={(e) => {
          if (pub && pub.google === false) {
            e.preventDefault();
            setErr("Google sign-in isn't set up on this server yet. Add GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET, then restart.");
          }
        }}
      >
        <GoogleMark />
        {up ? "Sign up with Google" : "Sign in with Google"}
      </a>
      <div className="my-[18px] flex items-center gap-3.5 text-xs font-extrabold uppercase tracking-wider text-[#7A8478]">
        <span className="h-0.5 flex-1 bg-ink/15" />
        or use your email
        <span className="h-0.5 flex-1 bg-ink/15" />
      </div>

      <form className="flex flex-col gap-3.5" onSubmit={onSubmit} noValidate>
        {err && (
          <div className="rounded-[14px] border-2 border-[#C62828] bg-[rgba(198,40,40,.12)] px-3.5 py-3 text-sm font-semibold text-[#C62828]" role="alert">
            {err}
          </div>
        )}
        {note && (
          <div className="rounded-[14px] border-2 border-green bg-[rgba(134,224,26,.22)] px-3.5 py-3 text-sm font-semibold text-jalapeno">{note}</div>
        )}
        {up && <Field label="Your name" name="name" autoComplete="name" maxLength={80} value={name} onChange={(e) => setName(e.target.value)} />}
        <Field label="Email" name="email" type="email" autoComplete="email" required value={email} onChange={(e) => setEmail(e.target.value)} />
        <Field
          label="Password"
          name="password"
          type="password"
          autoComplete={up ? "new-password" : "current-password"}
          required
          minLength={8}
          placeholder={up ? "Choose a password" : "Your password"}
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
        {!up && (
          <p className="m-0 flex justify-end">
            <Link to="/reset" className="text-[13px] font-bold text-gum no-underline hover:underline">
              Forgot password?
            </Link>
          </p>
        )}
        {up && <p className="m-0 text-center text-[13px] font-medium text-[#7A8478]">At least 8 characters.</p>}
        <Btn type="submit" variant="primary" className="mt-2 h-[52px] w-full text-base" disabled={busy}>
          {up ? "Create account" : "Sign in"}
        </Btn>
      </form>
      <p className="mt-3.5 text-center text-xs font-medium leading-relaxed text-[#7A8478]">
        By continuing you agree to our <Link to="/terms" className="font-semibold text-[#4A5248]">Terms</Link> and{" "}
        <Link to="/privacy" className="font-semibold text-[#4A5248]">Privacy Policy</Link>.
      </p>
      <p className="mt-[22px] text-center text-[15px] font-medium text-[#4A5248]">
        {up ? (
          <>
            Already have an account? <Link to="/login" className="font-extrabold text-gum no-underline hover:underline">Sign in</Link>
          </>
        ) : (
          <>
            New to SAWPD? <Link to="/signup" className="font-extrabold text-gum no-underline hover:underline">Create an account</Link>
          </>
        )}
      </p>
    </Shell>
  );
}

function Shell({ children, year }: { children: React.ReactNode; year: number }) {
  return (
    <div className="grid min-h-screen bg-soft font-sans text-ink md:grid-cols-[1.05fr_1fr]">
      <aside className="relative hidden min-h-screen flex-col justify-between overflow-hidden bg-jalapeno p-10 text-soft md:flex">
        <div className="pointer-events-none absolute -right-[90px] -top-20 h-[340px] w-[340px] animate-[drift_10s_ease-in-out_infinite] rounded-full bg-green opacity-85" />
        <div className="pointer-events-none absolute bottom-[12%] -left-[60px] h-[220px] w-[220px] animate-[drift_12s_ease-in-out_infinite_reverse] rounded-full bg-gum opacity-55" />
        <div className="pointer-events-none absolute -bottom-10 right-[18%] h-40 w-40 animate-[drift_14s_ease-in-out_infinite] rounded-full bg-peach opacity-80" />
        <div className="pointer-events-none absolute right-[14%] top-[38%] h-[90px] w-[90px] animate-[wiggle_7s_ease-in-out_infinite] rounded-[28px] border-[3px] border-ink bg-lemon" />
        <div className="relative z-[1]">
          <BrandMark className="text-soft [&_i]:border-soft" />
        </div>
        <div className="relative z-[1]">
          <h1 className="font-display mt-7 max-w-[14ch] text-[clamp(34px,3.8vw,48px)] leading-[1.22] tracking-wide text-soft">
            <span className="block pb-[0.06em]">Clips from every stream,</span>
            <span className="block">
              <em className="mt-[0.18em] inline-block not-italic rounded-[0.14em] bg-green px-[0.16em] py-[0.1em] leading-[1.22] text-ink">without watching all of it.</em>
            </span>
          </h1>
          <ul className="mt-7 flex max-w-[380px] list-none flex-col gap-3 p-0 text-[15px] font-medium text-soft/80">
            {[
              "Records live streams and clips them as they happen",
              "Vertical shorts with word-by-word captions and a hook",
              "Captioned clips ready for Shorts, Reels and TikTok",
            ].map((t) => (
              <li key={t} className="flex items-start gap-3 rounded-2xl border-2 border-soft/18 bg-black/20 px-3.5 py-3">
                <Icon d={paths.check} className="mt-0.5 shrink-0 text-green" />
                <span>{t}</span>
              </li>
            ))}
          </ul>
        </div>
        <small className="relative z-[1] text-[13px] font-medium text-soft/50">
          © {year} SAWPD · <Link to="/privacy" className="text-inherit hover:text-green">Privacy</Link> ·{" "}
          <Link to="/terms" className="text-inherit hover:text-green">Terms</Link>
        </small>
        <style>{`
          @keyframes drift{0%,100%{transform:translate(0,0)}50%{transform:translate(16px,-20px)}}
          @keyframes wiggle{0%,100%{transform:rotate(18deg)}50%{transform:rotate(28deg) translateY(-8px)}}
        `}</style>
      </aside>
      <main className="relative grid place-items-center p-6 md:p-10">
        <div className="pointer-events-none absolute inset-2.5 rounded-[28px] border-2 border-dashed border-ink/12 md:inset-4" />
        <div className="relative z-[1] w-full max-w-[420px] rounded-[28px] border-[3px] border-ink bg-cream px-8 py-9 shadow-[12px_12px_0_#5B2A8C]">
          <BrandMark size="sm" className="mb-[22px] text-ink md:hidden" />
          {children}
        </div>
      </main>
    </div>
  );
}

function GoogleMark() {
  return (
    <svg width={20} height={20} viewBox="0 0 48 48" aria-hidden>
      <path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9.1 3.6l6.8-6.8C35.8 2.4 30.3 0 24 0 14.6 0 6.5 5.4 2.6 13.2l7.9 6.2C12.4 13.7 17.7 9.5 24 9.5z" />
      <path fill="#4285F4" d="M46.6 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.7c-.6 3-2.2 5.5-4.7 7.2l7.6 5.9c4.4-4.1 7-10.1 7-17.6z" />
      <path fill="#FBBC05" d="M10.5 28.6A14.5 14.5 0 0 1 9.7 24c0-1.6.3-3.2.8-4.6l-7.9-6.2A24 24 0 0 0 0 24c0 3.9.9 7.5 2.6 10.8l7.9-6.2z" />
      <path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.6-5.9c-2.1 1.4-4.9 2.3-8.3 2.3-6.3 0-11.6-4.2-13.5-9.9l-7.9 6.2C6.5 42.6 14.6 48 24 48z" />
    </svg>
  );
}
