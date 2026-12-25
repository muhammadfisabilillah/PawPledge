import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Dev: frontend (5173) memanggil backend FastAPI (8000) lewat proxy /api
export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      "/api": {
        target: "http://localhost:8000",
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ""),
      },
    },
  },
});
