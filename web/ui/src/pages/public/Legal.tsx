import { useEffect } from "react";
import { Link, useParams } from "react-router-dom";
import { BrandMark } from "@/components/BrandMark";
import { boot } from "@/api/client";
import { BtnLink } from "@/components/ui";

const TITLES: Record<string, string> = {
  terms: "Terms of Service",
  privacy: "Privacy Policy",
  "acceptable-use": "Acceptable Use Policy",
  "data-deletion": "Data deletion",
};

export function Legal() {
  const { page = "terms" } = useParams();
  const key = TITLES[page] ? page : "terms";
  const b = boot();
  const year = new Date().getFullYear();
  const contact = b.contact ? (
    <a href={`mailto:${b.contact}`}>{b.contact}</a>
  ) : (
    <>the contact details on our website</>
  );

  useEffect(() => {
    document.title = `${TITLES[key]} | SAWPD`;
    window.scrollTo({ top: 0 });
  }, [key]);

  return (
    <div className="min-h-screen bg-soft font-sans text-ink">
      <header className="sticky top-0 z-[2] border-b-2 border-ink bg-cream">
        <div className="mx-auto flex max-w-[860px] flex-wrap items-center gap-4 px-5 py-3">
          <BrandMark size="sm" className="text-ink" />
          <nav className="ml-auto flex max-w-full gap-0.5 overflow-x-auto rounded-[10px] bg-peach/40 p-1" aria-label="Legal pages">
            {Object.entries(TITLES).map(([slug, label]) => (
              <Link
                key={slug}
                to={`/${slug}`}
                className={`whitespace-nowrap rounded-lg px-3 py-1.5 text-sm font-semibold no-underline ${
                  key === slug ? "bg-green text-ink" : "text-[#4A5248] hover:bg-ink/5 hover:text-ink"
                }`}
              >
                {label === "Acceptable Use Policy" ? "Acceptable use" : label}
              </Link>
            ))}
          </nav>
        </div>
      </header>

      <main className="mx-auto max-w-[860px] px-5 pb-20 pt-10">
        {key === "terms" && <Terms name={b.legalName} site={b.site} law={b.law} contact={contact} />}
        {key === "privacy" && <Privacy name={b.legalName} site={b.site} contact={contact} />}
        {key === "acceptable-use" && <Acceptable contact={contact} />}
        {key === "data-deletion" && <Deletion name={b.legalName} site={b.site} contact={contact} />}
      </main>

      <footer className="border-t-2 border-ink bg-jalapeno px-6 py-14 text-sm text-soft/65">
        <div className="mx-auto flex max-w-[1160px] flex-wrap items-center justify-between gap-4">
          <span>© {year} SAWPD</span>
          <BtnLink to="/signup" variant="primary" className="h-10 px-4 text-sm">
            Sign up
          </BtnLink>
        </div>
      </footer>
    </div>
  );
}

function H1({ children }: { children: React.ReactNode }) {
  return <h1 className="font-display m-0 mb-1.5 text-[clamp(30px,4vw,40px)] leading-tight text-ink">{children}</h1>;
}
function Updated({ children }: { children: React.ReactNode }) {
  return <p className="mb-7 text-sm text-[#7A8478]">{children}</p>;
}
function H2({ children }: { children: React.ReactNode }) {
  return <h2 className="mb-2 mt-8 text-[19px] font-extrabold tracking-tight text-ink">{children}</h2>;
}
function P({ children }: { children: React.ReactNode }) {
  return <p className="leading-relaxed text-[#4A5248]">{children}</p>;
}
function Ul({ children }: { children: React.ReactNode }) {
  return <ul className="my-2 list-disc space-y-1 pl-5 text-[#4A5248]">{children}</ul>;
}

function Terms({ name, site, law, contact }: { name: string; site: string; law: string; contact: React.ReactNode }) {
  return (
    <article>
      <H1>Terms of Service</H1>
      <Updated>Last updated 13 November 2026</Updated>
      <P>
        These Terms are a binding agreement between you and {name} ("SAWPD", "we", "us") for the use of the website and app at {site}. By creating an
        account or using the Service you accept these Terms, our <Link to="/privacy">Privacy Policy</Link> and our{" "}
        <Link to="/acceptable-use">Acceptable Use Policy</Link>.
      </P>
      <H2>1. The Service</H2>
      <P>SAWPD finds moments in videos and live streams, cuts them into short vertical clips with captions and titles, and can post them to accounts you connect. Output may be inaccurate — you are responsible for reviewing anything before you publish.</P>
      <H2>2. Your account</H2>
      <Ul>
        <li>You must be at least 13 (or the higher local minimum) and able to enter a binding contract.</li>
        <li>Give accurate details, confirm your email and keep sign-in details secure.</li>
        <li>One person per account.</li>
      </Ul>
      <H2>3. Your content</H2>
      <Ul>
        <li>You keep ownership of videos you upload and clips made from them.</li>
        <li>Only process content you own or are authorised to use, and follow each platform's terms.</li>
        <li>You grant us a limited licence to store and process your content solely to provide the Service.</li>
      </Ul>
      <H2>4. Acceptable use</H2>
      <P>
        Follow our <Link to="/acceptable-use">Acceptable Use Policy</Link>. We may remove content or suspend accounts that break it.
      </P>
      <H2>5. Availability</H2>
      <P>
        <b>We do not guarantee that the Service will be available, uninterrupted, timely or error-free.</b> Keep your own copies of anything important.
      </P>
      <H2>6–14. More terms</H2>
      <P>
        Third-party platforms have their own terms. The Service is provided "as is". Liability is limited to the fullest extent permitted by law. These Terms are governed by {law}. Contact: {contact}.
      </P>
    </article>
  );
}

function Privacy({ name, site, contact }: { name: string; site: string; contact: React.ReactNode }) {
  return (
    <article>
      <H1>Privacy Policy</H1>
      <Updated>Last updated 13 November 2026</Updated>
      <P>
        This policy explains what {name} ("SAWPD") collects when you use {site}, why, who else handles it, how long we keep it and the choices you have.
      </P>
      <H2>What we collect</H2>
      <Ul>
        <li>
          <b>Account.</b> Email, name, password hash or Google ID.
        </li>
        <li>
          <b>What you give us.</b> Links, uploads, creators, settings.
        </li>
        <li>
          <b>What we make.</b> Videos, transcripts, clips, titles, captions, scores.
        </li>
        <li>
          <b>Connected accounts.</b> Access tokens if you connect YouTube, Instagram or TikTok.
        </li>
        <li>
          <b>Technical data.</b> Session records and logs for security.
        </li>
      </Ul>
      <H2>Why we use it</H2>
      <P>To provide the Service, keep accounts secure, and send account emails. We do not sell your information or use your videos to train AI models.</P>
      <H2>Google user data</H2>
      <div className="my-[18px] rounded-xl bg-peach/50 px-4 py-4 text-[#4A5248]">
        SAWPD's use of Google API data adheres to the{" "}
        <a href="https://developers.google.com/terms/api-services-user-data-policy" rel="noopener" className="text-gum">
          Google API Services User Data Policy
        </a>
        , including Limited Use.
      </div>
      <H2>Cookies</H2>
      <P>One essential sign-in cookie. No advertising or analytics cookies.</P>
      <H2>Contact</H2>
      <P>Privacy questions: {contact}</P>
    </article>
  );
}

function Acceptable({ contact }: { contact: React.ReactNode }) {
  return (
    <article>
      <H1>Acceptable Use Policy</H1>
      <Updated>Last updated 13 November 2026</Updated>
      <P>
        This policy is part of our <Link to="/terms">Terms</Link>. Breaking it can lead to content removal and suspension.
      </P>
      <H2>You must not use SAWPD to</H2>
      <Ul>
        <li>process content you do not own or have permission to use;</li>
        <li>create illegal, exploitative, violent, hateful or harassing content;</li>
        <li>mislead people, impersonate others, or publish spam;</li>
        <li>break the rules of YouTube, Twitch, Kick, Instagram or TikTok;</li>
        <li>create multiple accounts, or share or resell accounts;</li>
        <li>probe or overload our systems, or access data that is not yours.</li>
      </Ul>
      <H2>Reporting</H2>
      <P>Report misuse to {contact}.</P>
    </article>
  );
}

function Deletion({ name, site, contact }: { name: string; site: string; contact: React.ReactNode }) {
  return (
    <article>
      <H1>Data deletion</H1>
      <Updated>Last updated 25 November 2026</Updated>
      <P>You can remove what {name} holds about you at any time.</P>
      <H2>Disconnect an account</H2>
      <P>
        Open SAWPD at {site}, go to <b>Settings, Connected apps</b>, and press Disconnect.
      </P>
      <H2>Delete videos and account</H2>
      <Ul>
        <li>
          Delete any video from <b>Stage</b>.
        </li>
        <li>
          To delete your account, open <b>Settings, Security</b> and press <b>Delete my account</b>, or contact {contact}.
        </li>
      </Ul>
    </article>
  );
}
