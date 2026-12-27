import { defineConfig } from 'vite';
export default defineConfig({
  base: '/static/react/',
  build: { outDir: 'static/react', emptyOutDir: true },
  server: { proxy: { '/djangoapp': 'http://127.0.0.1:8000' } }
});
