import { createContext, useCallback, useContext, useRef, useState, type PropsWithChildren, type ReactNode } from "react";
import { Btn } from "./ui";

type AskOpts = {
  title: string;
  text: string;
  ok?: string;
  danger?: boolean;
};

const Ctx = createContext<(opts: AskOpts) => Promise<boolean>>(async () => false);

export function useAsk() {
  return useContext(Ctx);
}

export function DialogProvider({ children }: PropsWithChildren) {
  const [open, setOpen] = useState(false);
  const [opts, setOpts] = useState<AskOpts | null>(null);
  const [extra, setExtra] = useState<ReactNode>(null);
  const resolve = useRef<(v: boolean) => void>(() => {});

  const ask = useCallback((o: AskOpts) => {
    setOpts(o);
    setExtra(null);
    setOpen(true);
    return new Promise<boolean>((res) => {
      resolve.current = res;
    });
  }, []);

  const close = (v: boolean) => {
    setOpen(false);
    resolve.current(v);
  };

  return (
    <Ctx.Provider value={ask}>
      {children}
      {open && opts && (
        <div className="fixed inset-0 z-[90] grid place-items-center bg-black/70 p-4" onClick={() => close(false)}>
          <div
            className="w-full max-w-md rounded-2xl border border-app-line bg-app-card p-6 text-app-text shadow-2xl"
            onClick={(e) => e.stopPropagation()}
            role="dialog"
            aria-modal
          >
            <h2 className="m-0 text-xl font-bold tracking-tight">{opts.title}</h2>
            <p className="mt-2 text-sm text-app-dim">{opts.text}</p>
            {extra}
            <div className="mt-5 flex justify-end gap-2">
              <Btn type="button" variant="app" className="h-10 px-4 text-sm" onClick={() => close(false)}>
                Cancel
              </Btn>
              <Btn
                type="button"
                variant="app-primary"
                className={`h-10 px-4 text-sm ${opts.danger ? "!border-app-bad !bg-app-bad !text-white" : ""}`}
                onClick={() => close(true)}
              >
                {opts.ok || "Confirm"}
              </Btn>
            </div>
          </div>
        </div>
      )}
    </Ctx.Provider>
  );
}
