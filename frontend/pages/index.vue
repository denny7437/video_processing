<template>
  <div>
    <div class="text-center mb-12">
      <h1 class="text-4xl font-bold text-gray-900 mb-4">
        Результаты выполнения домашних заданий
      </h1>
      <p class="text-xl text-gray-600">
        Визуализация результатов оптимизации видео-пайплайна и Video Object Segmentation
      </p>
    </div>

    <div class="grid md:grid-cols-2 gap-8 mb-12">
      <div class="bg-white rounded-lg shadow-lg p-8 border border-gray-200">
        <h2 class="text-2xl font-semibold mb-4 text-blue-600">HW1: Видео-пайплайн</h2>
        <p class="text-gray-600 mb-6">
          10 задач по оптимизации видео-пайплайна: от базового декодирования до real-time обработки
        </p>
        <NuxtLink
          to="/hw1"
          class="inline-flex items-center px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
        >
          Перейти к заданиям
          <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
          </svg>
        </NuxtLink>
      </div>

      <div class="bg-white rounded-lg shadow-lg p-8 border border-gray-200">
        <h2 class="text-2xl font-semibold mb-4 text-green-600">HW2: Video Object Segmentation</h2>
        <p class="text-gray-600 mb-6">
          Два варианта реализации: стабилизация масок и VOS с переносом маски через оптический поток
        </p>
        <NuxtLink
          to="/hw2"
          class="inline-flex items-center px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors"
        >
          Перейти к заданиям
          <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
          </svg>
        </NuxtLink>
      </div>
    </div>

    <div class="bg-white rounded-lg shadow-lg p-8 border border-gray-200">
      <h2 class="text-2xl font-semibold mb-4">Логи выполнения</h2>
      <LogViewer />
    </div>
  </div>
</template>

<script setup lang="ts">
useHead({
  title: 'Главная - Video Processing HW'
})
</script>

