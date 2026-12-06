import "./bencho/bencho-tokens.css";
import "./bencho/card-swap/CardSwap.css";
import "./bencho/rolling-counter/Counter.css";
import "./bencho/toast-stack/ToastStack.css";
import "./bencho/seek/Seek.css";
import "./bencho/checklist/Checklist.css";

import { CardSwap } from "./bencho/card-swap/CardSwap";
import { Counter } from "./bencho/rolling-counter/Counter";
import { ToastStack } from "./bencho/toast-stack/ToastStack";
import { Seek } from "./bencho/seek/Seek";
import { Checklist } from "./bencho/checklist/Checklist";
import { mount, wrap } from "./mount";

function boot() {
  mount(document.getElementById("island-card-swap"), wrap(<CardSwap auto every={5} />));
  mount(document.getElementById("island-counter"), wrap(<Counter start={128} bounce={45} corner={16} />));
  mount(document.getElementById("island-toasts"), wrap(<ToastStack peek={14} gap={10} corner={18} />));
  mount(document.getElementById("island-seek"), wrap(<Seek />));
  mount(document.getElementById("island-checklist"), wrap(<Checklist />));
}

if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
else boot();
