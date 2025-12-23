<template>
  <div>
    <div class="mb-8">
      <NuxtLink
        to="/"
        class="inline-flex items-center text-blue-600 hover:text-blue-800 mb-4"
      >
        <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
        </svg>
        Назад на главную
      </NuxtLink>
      <h1 class="text-4xl font-bold text-gray-900 mb-4">HW2: Video Object Segmentation</h1>
      <p class="text-xl text-gray-600">
        Два варианта реализации систем видео-сегментации
      </p>
    </div>

    <div v-if="pending" class="flex justify-center p-8">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
    </div>

    <div v-else-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4 text-red-600">
      Ошибка загрузки данных: {{ error }}
    </div>

    <div v-else class="grid md:grid-cols-2 gap-8">
      <!-- Вариант A -->
      <div class="bg-white rounded-lg shadow-lg p-8 border border-gray-200">
        <h2 class="text-2xl font-semibold mb-4 text-blue-600">
          {{ hw2Data?.variant_a?.name }}
        </h2>
        <p class="text-gray-600 mb-6">
          {{ hw2Data?.variant_a?.description }}
        </p>
        <div class="mb-6">
          <h3 class="font-semibold mb-2">Методы сглаживания:</h3>
          <div class="flex flex-wrap gap-2">
            <span
              v-for="method in hw2Data?.variant_a?.methods"
              :key="method"
              class="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm"
            >
              {{ method }}
            </span>
          </div>
        </div>
        <NuxtLink
          to="/hw2/variant-a"
          class="inline-flex items-center px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
        >
          Перейти к варианту A
          <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
          </svg>
        </NuxtLink>
      </div>

      <!-- Вариант B -->
      <div class="bg-white rounded-lg shadow-lg p-8 border border-gray-200">
        <h2 class="text-2xl font-semibold mb-4 text-green-600">
          {{ hw2Data?.variant_b?.name }}
        </h2>
        <p class="text-gray-600 mb-6">
          {{ hw2Data?.variant_b?.description }}
        </p>
        <div class="mb-6">
          <h3 class="font-semibold mb-2">Выходные файлы:</h3>
          <div class="text-sm text-gray-600">
            {{ hw2Data?.variant_b?.outputs?.length || 0 }} визуализаций
          </div>
        </div>
        <NuxtLink
          to="/hw2/variant-b"
          class="inline-flex items-center px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors"
        >
          Перейти к варианту B
          <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" />
          </svg>
        </NuxtLink>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
const { data: tasksData, pending, error } = await useFetch('/api/tasks/list')
const hw2Data = computed(() => tasksData.value?.hw2)

useHead({
  title: 'HW2: Video Object Segmentation'
})
</script>

