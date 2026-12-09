import { createContext, useCallback, useContext, useState, type PropsWithChildren } from "react";

type ToastItem = { id: number; msg: string; kind: string };

const Ctx = createContext<(msg: string, kind?: string) => void>(() => {});

export function useToast() {
  return useContext(Ctx);
}

export function ToastProvider({ children }: PropsWithChildren) {
  const [items, setItems] = useState<ToastItem[]>([]);
  const toast = useCallback((msg: string, kind = "") => {
    const id = Date.now() + Math.random();
    setItems((xs) => [...xs, { id, msg, kind }]);
    setTimeout(() => setItems((xs) => xs.filter((t) => t.id !== id)), 4200);
  }, []);

  return (
    <Ctx.Provider value={toast}>
      {children}
      <div className="pointer-events-none fixed bottom-24 left-1/2 z-[80] flex w-[min(420px,92vw)] -translate-x-1/2 flex-col gap-2" role="status" aria-live="polite">
        {items.map((t) => (
          <div
            key={t.id}
            className={`pointer-events-auto rounded-2xl border-2 px-4 py-3 text-sm font-semibold shadow-lg ${
              t.kind === "bad"
                ? "border-app-bad bg-[#2a1212] text-app-bad"
                : t.kind === "good"
                  ? "border-app-good bg-[#142012] text-app-good"
                  : "border-app-line bg-app-card text-app-text"
            }`}
          >
            {t.msg}
          </div>
        ))}
      </div>
    </Ctx.Provider>
  );
}
