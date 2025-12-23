// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  compatibilityDate: '2025-12-24',
  devtools: { enabled: true },
  modules: ['@nuxtjs/tailwindcss'],
  css: ['~/assets/css/main.css'],
  app: {
    head: {
      title: 'Video Processing HW - Результаты',
      meta: [
        { charset: 'utf-8' },
        { name: 'viewport', content: 'width=device-width, initial-scale=1' },
        { name: 'description', content: 'Визуализация результатов домашних заданий по обработке видео' }
      ]
    }
  },
  server: {
    port: 3000
  },
  nitro: {
    compatibilityDate: '2025-12-24'
  },
  tailwindcss: {
    exposeConfig: false,
    viewer: false,
    injectPosition: 0
  }
})

