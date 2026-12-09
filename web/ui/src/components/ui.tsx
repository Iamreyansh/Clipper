import { Link, type LinkProps } from "react-router-dom";
import type { ButtonHTMLAttributes, InputHTMLAttributes, PropsWithChildren } from "react";

export function Btn({
  variant = "default",
  className = "",
  ...props
}: ButtonHTMLAttributes<HTMLButtonElement> & { variant?: "default" | "primary" | "ghost" | "app" | "app-primary" }) {
  const base =
    "inline-flex items-center justify-center gap-2 rounded-full border-2 font-bold transition-colors disabled:opacity-50 disabled:cursor-default";
  const variants = {
    default: "h-12 px-5 border-ink bg-cream text-ink hover:bg-ink hover:text-cream",
    primary: "h-12 px-5 border-ink bg-green text-ink hover:bg-ink hover:text-green",
    ghost: "h-12 px-5 border-current bg-transparent",
    app: "h-11 px-5 border-app-line-2 bg-app-card text-app-text hover:bg-app-muted rounded-full border",
    "app-primary": "h-11 px-5 border-app-brand bg-app-brand text-ink hover:bg-white rounded-full border",
  };
  return <button className={`${base} ${variants[variant]} ${className}`} {...props} />;
}

export function BtnLink({
  variant = "default",
  className = "",
  ...props
}: LinkProps & { variant?: "default" | "primary" | "ghost" | "app" | "app-primary" }) {
  const base =
    "inline-flex items-center justify-center gap-2 rounded-full border-2 font-bold transition-colors no-underline";
  const variants = {
    default: "h-12 px-5 border-ink bg-cream text-ink hover:bg-ink hover:text-cream",
    primary: "h-12 px-5 border-ink bg-green text-ink hover:bg-ink hover:text-green",
    ghost: "h-12 px-5 border-current bg-transparent",
    app: "h-11 px-5 border-app-line-2 bg-app-card text-app-text hover:bg-app-muted rounded-full border",
    "app-primary": "h-11 px-5 border-app-brand bg-app-brand text-ink hover:bg-white rounded-full border",
  };
  return <Link className={`${base} ${variants[variant]} ${className}`} {...props} />;
}

export function Field(props: InputHTMLAttributes<HTMLInputElement> & { label: string }) {
  const { label, className = "", id, ...rest } = props;
  const fid = id || rest.name || label.toLowerCase().replace(/\s+/g, "-");
  return (
    <label className="flex flex-col gap-1.5 text-xs font-extrabold uppercase tracking-wider text-[#4A5248]">
      {label}
      <input
        id={fid}
        className={`h-12 rounded-[14px] border-2 border-ink bg-white px-4 font-medium text-ink outline-none transition-colors hover:bg-soft focus:border-gum ${className}`}
        {...rest}
      />
    </label>
  );
}

export function Reveal({ children, className = "", delay = 0 }: PropsWithChildren<{ className?: string; delay?: number }>) {
  return (
    <div
      className={`animate-[fadeup_.75s_cubic-bezier(.2,.7,.2,1)_both] ${className}`}
      style={{ animationDelay: `${delay}s` }}
    >
      {children}
    </div>
  );
}
