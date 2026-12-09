import { Link } from "react-router-dom";

type Props = {
  to?: string;
  size?: "sm" | "md" | "lg";
  className?: string;
  as?: "link" | "span";
};

const sizeClass = {
  sm: "gap-1.5 text-[22px] [&_i]:h-2 [&_i]:w-2",
  md: "gap-2 text-2xl [&_i]:h-2.5 [&_i]:w-2.5",
  lg: "mb-4 gap-2.5 text-[clamp(26px,3.5vw,38px)] [&_i]:h-3 [&_i]:w-3",
};

/** Anton SAWPD wordmark + green spark — shared public logo. */
export function BrandMark({ to = "/", size = "md", className = "", as = "link" }: Props) {
  const cls = `font-display inline-flex items-center whitespace-nowrap uppercase tracking-wide leading-none no-underline ${sizeClass[size]} ${className}`;
  const body = (
    <>
      SAWPD{" "}
      <i
        aria-hidden
        className="brand-spark inline-block flex-none rounded-full border-2 border-current bg-[#86E01A]"
      />
    </>
  );
  if (as === "span") return <span className={cls}>{body}</span>;
  return (
    <Link to={to} aria-label="SAWPD home" className={cls}>
      {body}
    </Link>
  );
}
