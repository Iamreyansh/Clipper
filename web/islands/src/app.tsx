import "./bencho/bencho-tokens.css";
import "./bencho/seek/Seek.css";
import "./bencho/aspect/Aspect.css";
import "./bencho/slide-confirm/SlideConfirm.css";

import { Seek } from "./bencho/seek/Seek";
import { Aspect } from "./bencho/aspect/Aspect";
import { SlideConfirm } from "./bencho/slide-confirm/SlideConfirm";
import { mount, wrap } from "./mount";

declare global {
  interface Window {
    SawpdIslands?: {
      remount: () => void;
      mountSeek: (el: Element | null) => void;
      mountAspect: (el: Element | null) => void;
      mountSlideConfirm: (el: Element | null) => void;
    };
  }
}

function remount() {
  // ToastStack stays on the landing demo only — it always keeps three cards,
  // so mounting it in the app chrome made notifications look stuck.
  mount(document.getElementById("island-app-seek"), wrap(<Seek />));
  mount(document.getElementById("island-app-aspect"), wrap(<Aspect />));
  mount(document.getElementById("island-app-confirm"), wrap(<SlideConfirm />));
}

window.SawpdIslands = {
  remount,
  mountSeek: (el) => mount(el, wrap(<Seek />)),
  mountAspect: (el) => mount(el, wrap(<Aspect />)),
  mountSlideConfirm: (el) => mount(el, wrap(<SlideConfirm />)),
};

if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", remount);
else remount();
