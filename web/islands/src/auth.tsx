import "./bencho/bencho-tokens.css";
import "./bencho/label-input/LabelInput.css";

import { useEffect, useState } from "react";
import { LabelInput } from "./bencho/label-input/LabelInput";
import { mount, wrap } from "./mount";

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
    <div className="auth-islands" style={{ display: "flex", flexDirection: "column", gap: 14, alignItems: "stretch" }}>
      {signup && (
        <div style={{ display: "flex", justifyContent: "center" }}>
          <LabelInput field="Your name" name="name" autoComplete="name" corner={16} onValueChange={setName} />
        </div>
      )}
      <div style={{ display: "flex", justifyContent: "center" }}>
        <LabelInput field="Email" name="email" autoComplete="email" required corner={16} onValueChange={setEmail} />
      </div>
      <div style={{ display: "flex", justifyContent: "center" }}>
        <LabelInput
          field="Password"
          name="password"
          autoComplete={signup ? "new-password" : "current-password"}
          required
          corner={16}
          onValueChange={setPassword}
        />
      </div>
    </div>
  );
}

function boot() {
  const host = document.getElementById("island-auth-fields");
  if (!host) return;
  const signup = location.pathname === "/signup";
  mount(host, wrap(<AuthFields signup={signup} />));
}

if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
else boot();
