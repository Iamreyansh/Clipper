import { FormEvent, useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { BrandMark } from "@/components/BrandMark";
import { Btn, BtnLink, Reveal } from "@/components/ui";
import { Icon, paths } from "@/lib/icons";
import { useMe } from "@/api/hooks";

const WHO = [
  ["Clippers", "A streamer is live for six hours and the campaign pays per view. The clip that wins is the one posted first.", "SAWPD records the stream, checks it as often as every minute and has captioned clips ready while the stream is still going.", "Six-hour live streams", "Clips ready before it ends"],
  ["Streamers", "The best moment of a four-hour stream is somewhere in the VOD. Finding it the next morning is the job nobody wants.", "Paste the link. Moments come back cut, captioned and ranked for Shorts and Reels.", "Multi-hour VODs", "Highlights ranked by score"],
  ["Podcasters", "Ninety minutes recorded, two clips posted. The rest never leaves the feed.", "Every episode comes back as scored captioned verticals.", "60 to 120 minute episodes", "A scored set per episode"],
  ["Agencies", "Ten creators, ten streams a week, one editor. Clipping does not scale.", "Each creator gets a workspace with its own style and posting rules.", "Client streams", "A workspace per client"],
  ["Marketing teams", "Webinars are recorded, filed and forgotten.", "The recording goes in; captioned clips with titles come out the same afternoon.", "Webinars and demos", "Social clips, same day"],
] as const;

const FAQ = [
  ["Is SAWPD free?", "Yes. Free and open source. You run it on your own computer or server — no plans or fees."],
  ["Which AI does it use?", "Your own. Add a key for Gemini, OpenAI, Grok, Claude or OpenRouter, or a local model."],
  ["What happens without an AI key?", "SAWPD still clips the loudest moments with speech. A key lets the AI choose moments and write hooks."],
  ["Which videos work best?", "Talking and reacting: live streams, gaming VODs, podcasts, interviews. YouTube, Twitch, Kick, or upload a file."],
  ["How long are the clips?", "Vertical 9:16, 15–60 seconds by default. Blurred fill, zoomed frame or centre crop."],
  ["Can I change a clip afterwards?", "Yes — trim, rewrite hook and title, switch caption style and layout, then re-make it."],
  ["Can I clip any streamer?", "You are responsible for having the right to clip and post a creator's content."],
];

function LinkBar({ label, signedIn }: { label: string; signedIn: boolean }) {
  const nav = useNavigate();
  const onSubmit = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const v = new FormData(e.currentTarget).get("link");
    if (typeof v === "string" && v.trim()) {
      try {
        sessionStorage.setItem("sawpd_link", v.trim());
      } catch {
        /* ignore */
      }
    }
    nav(signedIn ? "/app" : "/signup");
  };
  return (
    <div className="flex flex-wrap items-center justify-center gap-3">
      <div className="flex-[1_1_560px] max-w-[560px] rounded-full border-2 border-ink bg-cream p-1.5 focus-within:bg-white">
        <form className="flex items-center gap-1.5" onSubmit={onSubmit}>
          <label className="flex min-w-0 flex-1 items-center gap-2.5 px-3.5">
            <Icon d={paths.link} className="shrink-0 text-[#7A8478]" />
            <input
              name="link"
              type="url"
              inputMode="url"
              placeholder="Paste a YouTube, Twitch or Kick link"
              className="h-12 min-w-0 flex-1 border-0 bg-transparent text-base font-medium text-ink outline-none placeholder:text-[#7A8478]"
              aria-label="Video link"
            />
          </label>
          <Btn type="submit" variant="primary" className="h-12 shrink-0">
            {label} <Icon d={paths.arrow} />
          </Btn>
        </form>
      </div>
      <span className="text-sm font-semibold text-[#7A8478]">or</span>
      <BtnLink to={signedIn ? "/app" : "/signup"} className="h-[58px] px-[22px]">
        <Icon d={paths.upload} /> Drop a file
      </BtnLink>
    </div>
  );
}

export function Landing() {
  const { data } = useMe();
  const signedIn = !!data?.user;
  const [who, setWho] = useState(0);
  const [stuck, setStuck] = useState(false);
  const year = new Date().getFullYear();

  useEffect(() => {
    document.title = "SAWPD: AI Clip Maker for Twitch, Kick & YouTube Live Streams";
    const onScroll = () => setStuck(window.scrollY > 4);
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  return (
    <div className="bg-soft text-ink font-sans">
      <header
        className={`sticky top-0 z-40 border-b-2 backdrop-blur-[14px] ${stuck ? "border-ink bg-soft/95" : "border-transparent bg-soft/88"}`}
      >
        <div className="mx-auto flex h-[68px] max-w-[1180px] items-center gap-5 px-6">
          <BrandMark size="sm" className="text-ink" />
          <nav className="hidden flex-1 justify-center gap-0.5 text-sm font-semibold md:flex" aria-label="Sections">
            {[
              ["#how", "How it works"],
              ["#features", "Features"],
              ["#open", "Open source"],
              ["#for", "Who it's for"],
              ["#faq", "FAQ"],
            ].map(([href, label]) => (
              <a key={href} href={href} className="rounded-full px-3 py-2 text-[#4A5248] hover:bg-ink/5 hover:text-ink">
                {label}
              </a>
            ))}
          </nav>
          {!signedIn && (
            <Link to="/login" className="hidden rounded-full px-3 py-2 text-sm font-bold text-ink hover:bg-ink/5 sm:inline">
              Sign in
            </Link>
          )}
          <BtnLink to={signedIn ? "/app" : "/signup"} variant="primary" className="h-[42px] px-[18px] text-sm">
            {signedIn ? "Open SAWPD" : "Sign up"}
          </BtnLink>
        </div>
      </header>

      <main>
        <section className="relative flex min-h-[min(92vh,980px)] flex-col overflow-hidden bg-soft pt-9">
          <div className="pointer-events-none absolute -right-[8%] top-[8%] h-[42vw] max-h-[520px] w-[42vw] max-w-[520px] animate-[floaty_9s_ease-in-out_infinite] rounded-full bg-green opacity-55" />
          <div className="pointer-events-none absolute -left-[4%] top-[42%] h-[28vw] max-h-[320px] w-[28vw] max-w-[320px] animate-[floaty_11s_ease-in-out_infinite_reverse] rounded-full bg-peach opacity-70" />
          <div className="pointer-events-none absolute bottom-[18%] right-[22%] h-[18vw] max-h-[200px] w-[18vw] max-w-[200px] animate-[floaty_13s_ease-in-out_infinite] rounded-full bg-gum opacity-35" />

          <div className="relative z-[2] mx-auto max-w-[920px] px-6 pt-3 text-center">
            <Reveal>
              <BrandMark as="span" size="lg" className="text-ink" />
            </Reveal>
            <Reveal delay={0.05}>
              <h1 className="font-display mx-auto max-w-[12ch] text-[clamp(48px,9vw,104px)] leading-[0.95] text-ink">
                Cut live streams <span className="rounded-[0.12em] bg-green px-[0.12em] pb-[0.02em] text-ink">while they are still live</span>
              </h1>
            </Reveal>
            <Reveal delay={0.12}>
              <p className="mx-auto mt-[18px] mb-[26px] max-w-[520px] text-[clamp(17px,2vw,20px)] font-medium text-[#4A5248]">
                Add a creator once. SAWPD records the stream, finds the best moments and hands you captioned verticals while it is still live.
              </p>
            </Reveal>
            <Reveal delay={0.2}>
              <LinkBar label="Cut now" signedIn={signedIn} />
            </Reveal>
            <Reveal delay={0.28}>
              <div className="mt-4 flex flex-wrap justify-center gap-x-[18px] gap-y-2 text-[13px] font-semibold text-[#4A5248]">
                {["Free and open source", "Uses your own AI key", "Runs on your own server"].map((t) => (
                  <span key={t} className="inline-flex items-center gap-1.5">
                    <Icon d={paths.check} size={15} className="text-jalapeno" /> {t}
                  </span>
                ))}
              </div>
            </Reveal>
          </div>

          <div className="relative z-[2] mx-auto mt-10 flex max-w-[860px] items-end justify-center gap-[18px] px-6 pb-12">
            {[
              ["/brand/demo-bounce.mp4", "/brand/demo-bounce.jpg", "Pop", "-4deg"],
              ["/brand/demo-hype.mp4", "/brand/demo-hype.jpg", "Loud", "0deg"],
              ["/brand/demo-clean.mp4", "/brand/demo-clean.jpg", "Soft", "4deg"],
            ].map(([src, poster, name, tilt], i) => (
              <figure key={name} className={`m-0 flex flex-[0_1_170px] flex-col items-center gap-2.5 ${i === 1 ? "basis-[200px] -translate-y-[18px] max-sm:basis-[220px] max-sm:translate-y-0" : "max-sm:hidden"}`}>
                <div
                  className="relative aspect-[9/16] w-full overflow-hidden rounded-[28px] border-[3px] border-ink bg-ink transition-transform hover:translate-y-[-6px] hover:rotate-0"
                  style={{ transform: `rotate(${tilt})` }}
                >
                  <video src={src} poster={poster} autoPlay muted loop playsInline preload="metadata" className="block h-full w-full object-cover" />
                </div>
                <figcaption className="text-center text-[13px] font-bold uppercase tracking-wider text-[#4A5248]">
                  <b className="block text-[15px] normal-case tracking-normal text-ink">{name}</b>
                  caption style
                </figcaption>
              </figure>
            ))}
          </div>
          <p className="relative z-[2] -mt-7 pb-7 text-center text-[13px] font-semibold text-[#7A8478]">A few of the caption looks, rendered by SAWPD itself.</p>
        </section>

        <div className="relative overflow-hidden border-y-[3px] border-ink bg-green">
          <p className="pt-[18px] text-center text-xs font-extrabold uppercase tracking-[0.16em] text-jalapeno">Clips from · Posts to</p>
          <div className="flex flex-wrap justify-center gap-7 px-6 py-3.5 md:gap-14">
            <div className="flex flex-wrap justify-center gap-[22px]">
              {["YouTube", "Twitch", "Kick", "Your files"].map((s) => (
                <span key={s} className="font-display text-[clamp(22px,3vw,34px)] tracking-wide text-ink">
                  {s}
                </span>
              ))}
            </div>
            <div className="flex flex-wrap justify-center gap-[22px]">
              {["Shorts", "Reels", "TikTok"].map((s) => (
                <span key={s} className="font-display text-[clamp(22px,3vw,34px)] tracking-wide text-ink">
                  {s}
                </span>
              ))}
            </div>
          </div>
          <div className="overflow-hidden pb-[18px] [mask-image:linear-gradient(90deg,transparent,#000_10%,#000_90%,transparent)]">
            <div className="font-display flex w-max animate-[slide_28s_linear_infinite] gap-12 whitespace-nowrap text-[28px] tracking-wide text-jalapeno">
              <span>Live clipping · Word-by-word captions · Your AI key · Free & open source · Scored moments · Vertical 9:16 ·&nbsp;</span>
              <span>Live clipping · Word-by-word captions · Your AI key · Free & open source · Scored moments · Vertical 9:16 ·&nbsp;</span>
            </div>
          </div>
        </div>

        <section id="open" className="border-b-[3px] border-ink bg-jalapeno px-0 py-[88px] text-soft">
          <div className="mx-auto max-w-[1180px] px-6">
            <p className="mb-3.5 text-[13px] font-extrabold uppercase tracking-[0.14em] text-green">Open source</p>
            <h2 className="font-display max-w-[18ch] text-[clamp(40px,6.2vw,72px)] leading-[0.95] text-soft">
              Free to use. <span className="text-green">Your machine. Your key.</span>
            </h2>
            <p className="mt-4 max-w-[540px] text-lg font-medium text-soft/70">
              Install it, add an API key for the AI you like, and every feature is yours: no plans, no seats and no limits.
            </p>
            <div className="mt-10 grid gap-4 md:grid-cols-3">
              {[
                ["Free", "and open source", "Read the code, change it, host it yourself."],
                ["Your key", "any AI you like", "Gemini, OpenAI, Grok, Claude, OpenRouter, or a local model."],
                ["Your data", "your server", "Speech is transcribed on your machine. Videos and clips stay there."],
              ].map(([t, s, d]) => (
                <div
                  key={t}
                  className="rounded-3xl border-2 border-soft/20 bg-jalapeno-2 p-7 transition-colors hover:border-ink hover:bg-green hover:text-ink"
                >
                  <b className="font-display block text-[clamp(36px,4vw,52px)] leading-[0.95] tracking-wide">
                    {t}
                    <small className="mt-2 block font-sans text-sm font-bold uppercase tracking-wider opacity-55">{s}</small>
                  </b>
                  <span className="mt-4 block text-[15px] font-medium leading-snug opacity-65">{d}</span>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section id="how" className="border-b-[3px] border-ink bg-cream py-[88px]">
          <div className="mx-auto max-w-[1180px] px-6">
            <p className="mb-3.5 text-[13px] font-extrabold uppercase tracking-[0.14em] text-gum">How it works</p>
            <h2 className="font-display max-w-[16ch] text-[clamp(40px,6.2vw,72px)] leading-[0.95]">
              Three steps from a stream <span className="opacity-35">to a folder of clips.</span>
            </h2>
            <div className="mt-12 grid gap-5">
              {[
                ["01", "#FFF6E8", "Paste a link, upload, or add a streamer", "Drop in a YouTube, Twitch or Kick link, or upload a file. For live streams, add the channel once and SAWPD records when they go live."],
                ["02", "#F0FFE0", "The AI finds the moments", "The recording is transcribed, strongest moments are scored, and each is cut into a vertical clip with captions timed to the voice."],
                ["03", "#F3E8FF", "Download, post, or keep editing", "Every clip arrives captioned and scored, with a hook, title, description and hashtags. Trim, restyle, download or queue to post."],
              ].map(([no, bg, title, body]) => (
                <div key={no} className="grid items-center gap-7 rounded-3xl border-2 border-ink p-7 md:grid-cols-[auto_1fr]" style={{ background: bg }}>
                  <span className="font-display grid h-16 w-16 place-items-center rounded-[18px] bg-ink text-[28px] tracking-wide text-green">{no}</span>
                  <div>
                    <h3 className="mb-2.5 text-2xl font-extrabold tracking-tight text-ink">{title}</h3>
                    <p className="text-base font-medium text-[#4A5248]">{body}</p>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section id="features" className="border-b-[3px] border-ink bg-gum py-[88px] text-soft">
          <div className="mx-auto max-w-[1180px] px-6">
            <p className="mb-3.5 text-[13px] font-extrabold uppercase tracking-[0.14em] text-lemon">Features</p>
            <h2 className="font-display max-w-[16ch] text-[clamp(40px,6.2vw,72px)] leading-[0.95]">
              The parts of clipping <span className="text-lemon">that eat your week.</span>
            </h2>
            <div className="mt-10 grid gap-4 md:grid-cols-2">
              {[
                ["Scored by two separate judges", "One AI reads what was said. Another sees loudness and chat. A clip is made when both agree.", "live"],
                ["Captions, styled once", "Word-by-word captions with key words highlighted and a hook on top. Pick a look per creator.", null],
                ["Clips while they are still live", "Add a channel and SAWPD can start recording when they go live, checking as often as every minute.", "live"],
                ["Every AI call accounted for", "Each AI check is listed with the creator, video and tokens used.", null],
              ].map(([title, body, id]) => (
                <div
                  key={title as string}
                  id={id || undefined}
                  className="flex flex-col gap-[18px] rounded-3xl border-2 border-soft/25 bg-black/20 p-[26px] transition hover:-translate-y-1 hover:border-ink hover:bg-soft hover:text-ink"
                >
                  <div>
                    <h3 className="mb-2 text-[22px] font-extrabold leading-snug tracking-tight">{title}</h3>
                    <p className="max-w-[440px] text-[15px] font-medium opacity-70">{body}</p>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section id="for" className="border-b-[3px] border-ink bg-peach py-[88px]">
          <div className="mx-auto max-w-[1180px] px-6">
            <h2 className="font-display max-w-[18ch] text-[clamp(40px,6.2vw,72px)] leading-[0.95]">
              Built for anyone with long footage <span className="text-jalapeno">and no time to cut it.</span>
            </h2>
            <div className="mt-7 flex flex-wrap gap-2" role="tablist" aria-label="Who SAWPD is for">
              {WHO.map((w, i) => (
                <button
                  key={w[0]}
                  type="button"
                  role="tab"
                  aria-selected={who === i}
                  onClick={() => setWho(i)}
                  className={`h-11 rounded-full border-2 border-ink px-[18px] text-sm font-bold transition-colors ${who === i ? "bg-ink text-peach" : "bg-transparent text-ink hover:bg-ink/10"}`}
                >
                  {w[0]}
                </button>
              ))}
            </div>
            <div className="mt-[22px] grid items-center gap-9 rounded-3xl border-2 border-ink bg-cream p-8 md:grid-cols-[1.25fr_.75fr]">
              <div>
                <p className="mb-3 text-[13px] font-extrabold uppercase tracking-[0.12em] text-gum">{WHO[who][0]}</p>
                <p className="text-[clamp(22px,2.4vw,28px)] font-extrabold leading-snug tracking-tight text-ink">{WHO[who][1]}</p>
                <p className="mt-4 text-base font-medium text-[#4A5248]">{WHO[who][2]}</p>
              </div>
              <div className="flex flex-col gap-3.5 rounded-2xl border-2 border-ink bg-soft p-[22px]">
                <div>
                  <small className="block text-[11px] font-extrabold uppercase tracking-wider text-[#7A8478]">From</small>
                  <b className="text-[17px] font-extrabold text-ink">{WHO[who][3]}</b>
                </div>
                <div className="text-gum">
                  <Icon d={paths.arrow} />
                </div>
                <div>
                  <small className="block text-[11px] font-extrabold uppercase tracking-wider text-[#7A8478]">To</small>
                  <b className="text-[17px] font-extrabold text-ink">{WHO[who][4]}</b>
                </div>
              </div>
            </div>
          </div>
        </section>

        <section id="faq" className="border-b-[3px] border-ink bg-soft py-[88px]">
          <div className="mx-auto grid max-w-[1180px] gap-12 px-6 md:grid-cols-[.85fr_1.15fr]">
            <div>
              <p className="mb-3.5 text-[13px] font-extrabold uppercase tracking-[0.14em] text-[#4A5248]/FAQ</p>
              <h2 className="font-display text-[clamp(40px,6.2vw,72px)] leading-[0.95]">
                Got any <span className="opacity-35">questions left?</span>
              </h2>
              <p className="mt-4 max-w-[540px] text-lg font-medium text-[#4A5248]">The things people ask before they run their first stream through SAWPD.</p>
            </div>
            <div>
              {FAQ.map(([q, a], i) => (
                <details key={q} open={i === 0} className="border-t-2 border-ink py-4 last:border-b-2">
                  <summary className="flex cursor-pointer list-none items-center justify-between gap-3.5 text-lg font-extrabold text-ink [&::-webkit-details-marker]:hidden">
                    {q}
                    <span className="text-[28px] font-normal text-gum">+</span>
                  </summary>
                  <p className="mt-3 text-base font-medium text-[#4A5248]">{a}</p>
                </details>
              ))}
            </div>
          </div>
        </section>

        <section className="border-b-[3px] border-ink bg-green py-24 text-center">
          <div className="mx-auto max-w-[1180px] px-6">
            <h2 className="font-display mx-auto max-w-[14ch] text-[clamp(40px,6.2vw,72px)] leading-[0.95] text-ink">Your last stream is a week of clips.</h2>
            <p className="mx-auto mt-4 mb-7 max-w-[540px] text-lg font-semibold text-jalapeno">Paste the link and see what the AI picks. Free and open source, on your own AI key.</p>
            <LinkBar label="Get clips" signedIn={signedIn} />
          </div>
        </section>
      </main>

      <footer className="bg-ink px-0 pb-7 pt-16 text-sm font-medium text-soft/65">
        <div className="mx-auto max-w-[1160px] px-6">
          <div className="grid gap-8 md:grid-cols-[1.4fr_repeat(3,1fr)]">
            <div>
              <BrandMark size="sm" className="mb-3.5 text-soft" />
              <p className="mb-[18px] max-w-[300px] leading-relaxed">AI clipping for Twitch, Kick and YouTube streams. Free and open source.</p>
              <BtnLink to="/signup" variant="primary" className="h-[42px] px-[18px] text-sm">
                Sign up
              </BtnLink>
            </div>
            {[
              ["Product", [["/#how", "How it works"], ["/#features", "Features"], ["/#live", "Live clipping"], ["/#open", "Open source"], ["/#faq", "FAQ"]]],
              ["Get started", [["/signup", "Create an account"], ["/login", "Sign in"], ["/reset", "Reset password"]]],
              ["Legal", [["/terms", "Terms of Service"], ["/privacy", "Privacy Policy"], ["/acceptable-use", "Acceptable Use"]]],
            ].map(([title, links]) => (
              <div key={title as string}>
                <h4 className="mb-3.5 mt-1 text-xs font-extrabold uppercase tracking-[0.12em] text-soft">{title as string}</h4>
                <ul className="m-0 flex list-none flex-col gap-2.5 p-0">
                  {(links as [string, string][]).map(([href, label]) => (
                    <li key={href}>
                      {href.startsWith("/#") ? (
                        <a href={href} className="text-soft/55 no-underline hover:text-green">
                          {label}
                        </a>
                      ) : (
                        <Link to={href} className="text-soft/55 no-underline hover:text-green">
                          {label}
                        </Link>
                      )}
                    </li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
          <div className="mt-11 flex flex-wrap justify-between gap-3 border-t border-soft/12 pt-5 text-[13px] text-soft/40">
            <span>© {year} SAWPD</span>
            <span>Free and open source.</span>
          </div>
        </div>
      </footer>

      <style>{`
        @keyframes floaty{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(12px,-18px) scale(1.04)}}
        @keyframes spark{50%{transform:scale(1.35);background:#E8FF6B}}
        @keyframes slide{to{transform:translateX(-50%)}}
        @keyframes fadeup{from{opacity:0;transform:translateY(28px)}to{opacity:1;transform:none}}
        @media (prefers-reduced-motion:reduce){*{animation:none!important}}
      `}</style>
    </div>
  );
}
