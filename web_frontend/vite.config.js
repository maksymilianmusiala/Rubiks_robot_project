import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react' // lub inny plugin, którego używasz

export default defineConfig({
  plugins: [react()],
  server: {
    host: true, // Pozwala na dostęp z innych urządzeń w sieci (0.0.0.0)
    allowedHosts: [
      'raspberrypi.local'
    ]
  }
})