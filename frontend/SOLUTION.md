# Решение проблемы с import.meta

## Проблема
Ошибка "Cannot use 'import.meta' outside a module" при использовании Tailwind CSS с Node.js 18.

## Решение

Понижена версия `@nuxtjs/tailwindcss` до `^6.8.4`, которая лучше совместима с Node.js 18.

## Что нужно сделать

1. **Остановите сервер** (Ctrl+C)

2. **Удалите node_modules и переустановите зависимости:**
```bash
cd frontend
rm -rf node_modules package-lock.json .nuxt .output
npm install
```

3. **Перезапустите сервер:**
```bash
npm run dev
```

## Альтернативное решение (если не помогло)

Если проблема сохраняется, можно попробовать использовать более старую версию:

```bash
cd frontend
npm install @nuxtjs/tailwindcss@6.5.0 --save-dev
rm -rf .nuxt .output
npm run dev
```

## Примечание

Рекомендуется обновить Node.js до версии 20+ для лучшей совместимости с современными пакетами.

