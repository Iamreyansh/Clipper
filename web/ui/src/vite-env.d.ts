/// <reference types="vite/client" />

interface SawpdBoot {
  site: string;
  legalName: string;
  contact: string;
  law: string;
}

interface Window {
  __SAWPD__?: SawpdBoot;
}
