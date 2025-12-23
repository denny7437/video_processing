# СРОЧНОЕ ИСПРАВЛЕНИЕ

## Проблема
Ошибка `import.meta` все еще возникает даже после понижения версии tailwindcss.

## Решение

Я понизил версию `@nuxtjs/tailwindcss` до `5.1.3` (стабильная версия, совместимая с Node.js 18) и создал правильную конфигурацию PostCSS.

## КРИТИЧЕСКИ ВАЖНО - Выполните эти команды:

```bash
cd frontend

# 1. Остановите сервер (Ctrl+C если еще не остановлен)

# 2. Полностью удалите все зависимости и кэш
rm -rf node_modules package-lock.json .nuxt .output

# 3. Переустановите зависимости
npm install

# 4. Перезапустите сервер
npm run dev
```

## Что изменено

1. **@nuxtjs/tailwindcss**: `^6.8.4` → `^5.1.3` (стабильная версия для Node.js 18)
2. **tailwindcss**: остался `^3.3.6` (совместимая версия)
3. Создан `postcss.config.js` с правильной конфигурацией
4. Создан `assets/css/main.css` с директивами @tailwind
5. Настроен `nuxt.config.ts` для использования кастомного CSS файла

## Если все еще не работает

Попробуйте использовать Tailwind через CDN (временное решение):

1. Удалите модуль: `npm uninstall @nuxtjs/tailwindcss`
2. Добавьте в `app.vue`:
```vue
<template>
  <NuxtLayout>
    <NuxtPage />
  </NuxtLayout>
</template>

<script setup>
useHead({
  link: [
    {
      rel: 'stylesheet',
      href: 'https://cdn.jsdelivr.net/npm/tailwindcss@3.3.6/dist/tailwind.min.css'
    }
  ]
})
</script>
```

Но сначала попробуйте переустановку с версией 5.1.3!

