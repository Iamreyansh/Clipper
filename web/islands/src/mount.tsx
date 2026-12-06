import { createRoot, type Root } from "react-dom/client";
import type { ReactNode } from "react";

const roots = new WeakMap<Element, Root>();

/** Mount (or remount) a React tree into an element. */
export function mount(el: Element | null, node: ReactNode) {
  if (!el) return;
  let root = roots.get(el);
  if (!root) {
    root = createRoot(el);
    roots.set(el, root);
  }
  root.render(node);
}

export function wrap(node: ReactNode) {
  return <div className="bencho-root">{node}</div>;
}
