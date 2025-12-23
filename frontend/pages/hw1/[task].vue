<template>
  <div>
    <div class="mb-8">
      <NuxtLink
        to="/hw1"
        class="inline-flex items-center text-blue-600 hover:text-blue-800 mb-4"
      >
        <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
        </svg>
        Назад к списку задач
      </NuxtLink>
      <h1 class="text-4xl font-bold text-gray-900 mb-2">{{ taskInfo?.name }}</h1>
      <p class="text-xl text-gray-600">{{ taskInfo?.description }}</p>
    </div>

    <div v-if="pending" class="flex justify-center p-8">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
    </div>

    <div v-else-if="error" class="bg-red-50 border border-red-200 rounded-lg p-4 text-red-600">
      Ошибка загрузки данных: {{ error }}
    </div>

    <div v-else class="space-y-8">
      <!-- Графики -->
      <div v-if="taskInfo?.outputs && taskInfo.outputs.length > 0" class="space-y-6">
        <h2 class="text-2xl font-semibold">Графики и визуализации</h2>
        <div
          v-for="output in taskInfo.outputs"
          :key="output"
          class="bg-white rounded-lg shadow p-6"
        >
          <h3 class="text-lg font-semibold mb-4 capitalize">
            {{ output.replace('_', ' ').replace('.png', '') }}
          </h3>
          <ImageOutput
            hw="hw1"
            :task="output.replace('.png', '')"
            :alt="`${taskInfo.name} - ${output}`"
          />
        </div>
      </div>

      <!-- Отчет -->
      <div v-if="taskInfo?.hasReport">
        <ReportViewer :hw="'hw1'" :task="task" />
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
const route = useRoute()
const task = route.params.task as string

const { data: tasksData, pending, error } = await useFetch('/api/tasks/list')
const taskInfo = computed(() => {
  const tasks = tasksData.value?.hw1 || []
  return tasks.find(t => t.id === task)
})

useHead({
  title: computed(() => `${taskInfo.value?.name || 'Задача'} - HW1`)
})
</script>

