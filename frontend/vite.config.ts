
import react from "@vitejs/plugin-react";
import { defineConfig } from "vitest/config";

export default defineConfig({
  plugins: [react()],

  server: {
    port: 5173,
    host: true,
    // Forward API calls to the local FastAPI server during development:
    // /api/games -> http://localhost:8000/api/v1/games (same mapping as nginx.conf).
    proxy: {
      "/api": {
        target: "http://localhost:8000",
        rewrite: (path) => path.replace(/^\/api(?!\/v1\/)/, "/api/v1"),
      },
    },
  },

  preview: {
    port: 4173,
    host: true,
  },

  test: {
    environment: "jsdom",
    globals: true,
    setupFiles: ["./src/test/setup.ts"],
    css: false,
    // The tests expect the mock API, also when a local .env sets VITE_USE_MOCKS=false.
    env: { VITE_USE_MOCKS: "true" },
    // The mock API answers every call after 300 ms, so a test that plays whole games needs 3-5 s;
    // Vitest's default limit of 5 s failed on a busy machine (#48).
    testTimeout: 15_000,
  },
});
