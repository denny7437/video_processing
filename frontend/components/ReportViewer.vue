<template>
  <div class="report-viewer bg-white rounded-lg shadow p-6">
    <h3 class="text-xl font-semibold mb-4">Отчет</h3>
    <div v-if="loading" class="flex items-center justify-center p-8">
      <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
    </div>
    <div v-else-if="error" class="text-red-600 p-4 bg-red-50 rounded">
      {{ error }}
    </div>
    <pre
      v-else
      class="bg-gray-50 p-4 rounded border overflow-x-auto text-sm font-mono"
    >{{ content }}</pre>
  </div>
</template>

<script setup lang="ts">
const props = defineProps<{
  hw: string
  task: string
}>()

const { data: content, pending: loading, error } = await useFetch<string>(
  `/api/outputs/${props.hw}/${props.task}?type=txt`,
  {
    onResponseError({ response }) {
      error.value = response.statusText || 'Не удалось загрузить отчет'
    }
  }
)
</script>

