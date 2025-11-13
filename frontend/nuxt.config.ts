import { defineNuxtConfig } from 'nuxt/config'

export default defineNuxtConfig({
  devtools: { enabled: true },
  ssr: true,
  modules: [
    '@pinia/nuxt',
    '@pinia-plugin-persistedstate/nuxt',
    '@nuxtjs/tailwindcss',
    '@vite-pwa/nuxt'
  ],
  css: ['~/assets/css/tailwind.css'],
  runtimeConfig: {
    public: {
      apiBase: process.env.NUXT_PUBLIC_API_BASE || 'http://localhost:8000',
      ttsEnabled: process.env.NUXT_PUBLIC_TTS_ENABLED === 'true',
      accessibilityMode: process.env.NUXT_PUBLIC_ACCESSIBILITY_MODE || 'standard'
    }
  },
  routeRules: {
    '/': { ssr: true },
    '/adventures/**': { ssr: true }
  },
  nitro: {
    preset: 'node-server'
  },
  pwa: {
    registerType: 'autoUpdate',
    manifest: {
      name: 'Les GnoMades',
      short_name: 'GnoMades',
      theme_color: '#0f172a',
      background_color: '#0f172a',
      display: 'standalone',
      lang: 'fr',
      icons: [
        {
          src: '/icons/icon-192.png',
          sizes: '192x192',
          type: 'image/png'
        },
        {
          src: '/icons/icon-512.png',
          sizes: '512x512',
          type: 'image/png'
        }
      ]
    },
    workbox: {
      navigateFallback: '/',
      globPatterns: ['**/*.{js,css,html,svg,png,ico,woff2}']
    }
  },
  tailwindcss: {
    viewer: false
  }
})
