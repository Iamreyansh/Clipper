import { FormEvent, useEffect, useState } from "react";
import { Link, useNavigate, useSearchParams } from "react-router-dom";
import { BrandMark } from "@/components/BrandMark";
import { Btn, Field } from "@/components/ui";
import { Icon, paths } from "@/lib/icons";
import { send } from "@/api/client";

export function Reset() {
  const [params] = useSearchParams();
  const token = params.get("t");
  const nav = useNavigate();
  const [email, setEmail] = useState("");
  const [pw, setPw] = useState("");
  const [pw2, setPw2] = useState("");
  const [err, setErr] = useState("");
  const [sent, setSent] = useState(false);
  const [busy, setBusy] = useState(false);
  const year = new Date().getFullYear();

  useEffect(() => {
    document.title = "Reset your SAWPD password";
  }, []);

  const ask = async (e: FormEvent) => {
    e.preventDefault();
    setErr("");
    if (!email.trim()) {
      setErr("Enter your email.");
      return;
    }
    setBusy(true);
    try {
      await send("/api/auth/forgot", { email: email.trim() });
      setSent(true);
    } catch (ex) {
      setErr(ex instanceof Error ? ex.message : "Something went wrong.");
      setBusy(false);
    }
  };

  const set = async (e: FormEvent) => {
    e.preventDefault();
    setErr("");
    if (pw.length < 8) {
      setErr("Use at least 8 characters.");
      return;
    }
    if (pw !== pw2) {
      setErr("The two passwords don't match.");
      return;
    }
    setBusy(true);
    try {
      await send("/api/auth/reset", { token, password: pw });
      nav("/app");
    } catch (ex) {
      setErr(ex instanceof Error ? ex.message : "Something went wrong.");
      setBusy(false);
    }
  };

  return (
    <div className="grid min-h-screen bg-soft font-sans text-ink md:grid-cols-[1.05fr_1fr]">
      <aside className="relative hidden min-h-screen flex-col justify-between overflow-hidden bg-jalapeno p-10 text-soft md:flex">
        <div className="pointer-events-none absolute -right-20 -top-16 h-72 w-72 rounded-full bg-green opacity-80" />
        <div className="relative z-[1]">
          <BrandMark className="text-soft [&_i]:border-soft" />
        </div>
        <div className="relative z-[1]">
          <h1 className="font-display max-w-[10ch] text-[clamp(42px,5vw,64px)] leading-[0.95] text-soft">
            Clips from every stream, <em className="not-italic bg-green px-1 text-ink">without watching all of it.</em>
          </h1>
          <ul className="mt-7 flex list-none flex-col gap-3 p-0 text-[15px] font-medium text-soft/80">
            {["Records live streams and clips them as they happen", "Vertical shorts with captions", "Free and open source"].map((t) => (
              <li key={t} className="flex gap-3 rounded-2xl border-2 border-soft/18 bg-black/20 px-3.5 py-3">
                <Icon d={paths.check} className="mt-0.5 text-green" />
                {t}
              </li>
            ))}
          </ul>
        </div>
        <small className="relative z-[1] text-[13px] text-soft/50">© {year} SAWPD</small>
      </aside>
      <main className="grid place-items-center p-6">
        <div className="w-full max-w-[420px] rounded-[28px] border-[3px] border-ink bg-cream px-8 py-9 shadow-[12px_12px_0_#5B2A8C]">
          <BrandMark size="sm" className="mb-6 text-ink md:hidden" />
          <h2 className="font-display text-[clamp(34px,4vw,44px)] leading-[0.95]">
            {token ? "Choose a new password" : "Reset your password"}
          </h2>
          <p className="mb-6 mt-2.5 text-[15px] font-medium text-[#4A5248]">
            {token
              ? "You'll be signed in, and signed out everywhere else."
              : "Enter the email you signed up with and we'll send you a link to choose a new password."}
          </p>

          {sent ? (
            <div className="rounded-[14px] border-2 border-green bg-[rgba(134,224,26,.22)] px-4 py-3.5 text-[15px] font-medium leading-relaxed text-jalapeno">
              If there's an account for that email, a reset link is on its way. It works for one hour. Check your spam folder if you don't see it.
            </div>
          ) : token ? (
            <form className="flex flex-col gap-3.5" onSubmit={set} noValidate>
              {err && <Err msg={err} />}
              <Field label="New password" type="password" autoComplete="new-password" required minLength={8} value={pw} onChange={(e) => setPw(e.target.value)} />
              <p className="-mt-2 text-[13px] text-[#7A8478]">At least 8 characters.</p>
              <Field label="Type it again" type="password" autoComplete="new-password" required minLength={8} value={pw2} onChange={(e) => setPw2(e.target.value)} />
              <Btn type="submit" variant="primary" className="mt-2 h-[52px] w-full" disabled={busy}>
                Save new password
              </Btn>
            </form>
          ) : (
            <form className="flex flex-col gap-3.5" onSubmit={ask} noValidate>
              {err && <Err msg={err} />}
              <Field label="Email" type="email" autoComplete="email" placeholder="you@example.com" required value={email} onChange={(e) => setEmail(e.target.value)} />
              <Btn type="submit" variant="primary" className="mt-2 h-[52px] w-full" disabled={busy}>
                Send reset link
              </Btn>
            </form>
          )}
          <p className="mt-[22px] text-center text-[15px] font-medium text-[#4A5248]">
            <Link to="/login" className="font-extrabold text-gum no-underline hover:underline">
              Back to sign in
            </Link>
          </p>
        </div>
      </main>
    </div>
  );
}

function Err({ msg }: { msg: string }) {
  return (
    <div className="rounded-[14px] border-2 border-[#C62828] bg-[rgba(198,40,40,.12)] px-3.5 py-3 text-sm font-semibold text-[#C62828]" role="alert">
      {msg}
    </div>
  );
}
