import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    host: '127.0.0.1',
  },
  preview: {
    port: 4173,
    host: '127.0.0.1',
  },
  optimizeDeps: {
    exclude: ['@rive-app/webgl2'],
  },
  build: {
    chunkSizeWarningLimit: 750,
    rollupOptions: {
      output: {
        manualChunks: {
          'rive-webgl2': ['@rive-app/webgl2'],
          react: ['react', 'react-dom'],
        },
      },
    },
  },
});
