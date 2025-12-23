# Финальное решение проблемы с import.meta

## Проблема
Ошибка "Cannot use 'import.meta' outside a module" в файле `tailwindcss/tailwind.css` из node_modules.

## Причина
Tailwind CSS версии 3.4.x использует `import.meta`, который не поддерживается PostCSS в текущей конфигурации для Node.js 18.

## Решение

Понижена версия `tailwindcss` до `^3.3.6`, которая не использует `import.meta` и совместима с Node.js 18.

## Что нужно сделать

1. **Остановите сервер** (Ctrl+C)

2. **Полностью переустановите зависимости:**
```bash
cd frontend
rm -rf node_modules package-lock.json .nuxt .output
npm install
```

3. **Перезапустите сервер:**
```bash
npm run dev
```

## Если проблема сохраняется

Попробуйте еще более старую версию:

```bash
cd frontend
npm install tailwindcss@3.3.0 --save-dev
rm -rf .nuxt .output
npm run dev
```

## Рекомендация

Для лучшей совместимости рекомендуется обновить Node.js до версии 20+:
- Используйте nvm: `nvm install 20 && nvm use 20`
- Или обновите Node.js через официальный установщик

