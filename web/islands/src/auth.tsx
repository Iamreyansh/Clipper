import "./bencho/bencho-tokens.css";
import "./bencho/label-input/LabelInput.css";

import { useEffect, useState } from "react";
import { LabelInput } from "./bencho/label-input/LabelInput";
import { mount } from "./mount";

function sync(id: string, value: string) {
  const el = document.getElementById(id) as HTMLInputElement | null;
  if (el) {
    el.value = value;
    el.dispatchEvent(new Event("input", { bubbles: true }));
  }
}

function AuthFields({ signup }: { signup: boolean }) {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  useEffect(() => { sync("name", name); }, [name]);
  useEffect(() => { sync("email", email); }, [email]);
  useEffect(() => { sync("password", password); }, [password]);

  return (
    <div className="auth-islands" style={{ display: "flex", flexDirection: "column", gap: 14, width: "100%" }}>
      {signup && (
        <LabelInput field="Your name" name="name" autoComplete="name" corner={16} onValueChange={setName} />
      )}
      <LabelInput field="Email" name="email" autoComplete="email" required corner={16} onValueChange={setEmail} />
      <LabelInput
        field="Password"
        name="password"
        autoComplete={signup ? "new-password" : "current-password"}
        required
        corner={16}
        onValueChange={setPassword}
      />
    </div>
  );
}

function boot() {
  const host = document.getElementById("island-auth-fields");
  if (!host) return;
  const signup = location.pathname === "/signup";
  /* Host already has .bencho-root — don't wrap again (nested root resets dark ink). */
  mount(host, <AuthFields signup={signup} />);
}

if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
else boot();
