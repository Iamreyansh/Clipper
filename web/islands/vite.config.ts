import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { resolve } from "path";

// Multi-entry islands: each page loads only the mounts it needs.
export default defineConfig({
  plugins: [react()],
  // Served by FastAPI at /islands/* from web/islands/dist
  base: "/islands/",
  build: {
    outDir: "dist",
    emptyOutDir: true,
    cssCodeSplit: true,
    rollupOptions: {
      input: {
        landing: resolve(__dirname, "src/landing.tsx"),
        auth: resolve(__dirname, "src/auth.tsx"),
        app: resolve(__dirname, "src/app.tsx"),
      },
      output: {
        entryFileNames: "[name].js",
        chunkFileNames: "chunks/[name]-[hash].js",
        assetFileNames: "assets/[name][extname]",
      },
    },
  },
});
