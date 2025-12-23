<template>
  <NuxtLink
    :to="`/hw${hwNumber}/${task.id}`"
    class="block bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow p-6 border border-gray-200 hover:border-blue-500"
  >
    <div class="flex items-start justify-between mb-2">
      <h3 class="text-lg font-semibold text-gray-900">
        {{ task.name }}
      </h3>
      <span class="text-sm text-gray-500 bg-gray-100 px-2 py-1 rounded">
        {{ task.id }}
      </span>
    </div>
    <p class="text-gray-600 text-sm mb-4">
      {{ task.description }}
    </p>
    <div class="flex items-center gap-2 text-sm text-gray-500">
      <span v-if="task.outputs.length > 0" class="flex items-center gap-1">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
        </svg>
        {{ task.outputs.length }} графиков
      </span>
      <span v-if="task.hasReport" class="flex items-center gap-1">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
        </svg>
        Отчет
      </span>
    </div>
  </NuxtLink>
</template>

<script setup lang="ts">
defineProps<{
  task: {
    id: string
    name: string
    description: string
    outputs: string[]
    hasReport: boolean
  }
  hwNumber: number
}>()
</script>

