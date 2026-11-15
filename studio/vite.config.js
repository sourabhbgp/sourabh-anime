import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';
import { fileURLToPath } from 'node:url';

// The page lives in web/. `npm start` builds it once and the Node server serves dist/.
// `npm run dev` (only while changing the page) proxies /api and /media to the server on 4747.
export default defineConfig({
  root: 'web',
  plugins: [react(), tailwindcss()],
  resolve: { alias: { '@': fileURLToPath(new URL('./web/src', import.meta.url)) } },
  server: {
    host: '127.0.0.1',
    port: 4748,
    strictPort: true,
    proxy: { '/api': 'http://127.0.0.1:4747', '/media': 'http://127.0.0.1:4747' },
  },
  build: { outDir: '../dist', emptyOutDir: true, chunkSizeWarningLimit: 1500 },
});
