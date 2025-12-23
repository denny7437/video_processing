<template>
  <div>
    <div class="mb-8">
      <NuxtLink
        to="/hw2"
        class="inline-flex items-center text-blue-600 hover:text-blue-800 mb-4"
      >
        <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
        </svg>
        Назад к вариантам
      </NuxtLink>
      <h1 class="text-4xl font-bold text-gray-900 mb-2">
        {{ hw2Data?.variant_b?.name }}
      </h1>
      <p class="text-xl text-gray-600 mb-4">
        {{ hw2Data?.variant_b?.description }}
      </p>
    </div>

    <div v-if="pending" class="flex justify-center p-8">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
    </div>

    <div v-else-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4 text-red-600">
      Ошибка загрузки данных: {{ error }}
    </div>

    <div v-else class="space-y-8">
      <!-- Все визуализации -->
      <div class="space-y-6">
        <h2 class="text-2xl font-semibold">Визуализации результатов</h2>
        
        <div
          v-for="output in hw2Data?.variant_b?.outputs"
          :key="output"
          class="bg-white rounded-lg shadow p-6"
        >
          <h3 class="text-lg font-semibold mb-4 capitalize">
            {{ output.replace('_', ' ').replace('.png', '').replace('error analysis', 'Анализ ошибок') }}
          </h3>
          <ImageOutput
            hw="hw2"
            :task="output.replace('.png', '')"
            variant="b"
            :alt="output"
          />
        </div>
      </div>

      <!-- Логи -->
      <div>
        <h2 class="text-2xl font-semibold mb-4">Логи выполнения</h2>
        <LogViewer />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
const { data: tasksData, pending, error } = await useFetch('/api/tasks/list')
const hw2Data = computed(() => tasksData.value?.hw2)

useHead({
  title: 'HW2 Вариант B: VOS с переносом маски'
})
</script>

