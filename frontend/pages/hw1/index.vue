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
      <h1 class="text-4xl font-bold text-gray-900 mb-4">HW1: Видео-пайплайн</h1>
      <p class="text-xl text-gray-600">
        10 задач по оптимизации видео-пайплайна для обработки видео
      </p>
    </div>

    <div v-if="pending" class="flex justify-center p-8">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
    </div>

    <div v-else-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4 text-red-600">
      Ошибка загрузки данных: {{ error }}
    </div>

    <div v-else class="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
      <TaskCard
        v-for="task in tasks"
        :key="task.id"
        :task="task"
        :hw-number="1"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
const { data: tasksData, pending, error } = await useFetch('/api/tasks/list')
const tasks = computed(() => tasksData.value?.hw1 || [])

useHead({
  title: 'HW1: Видео-пайплайн'
})
</script>

