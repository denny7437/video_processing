<template>
  <div class="log-viewer bg-white rounded-lg shadow">
    <div class="p-4 border-b flex items-center justify-between">
      <h3 class="text-xl font-semibold">Логи выполнения</h3>
      <select
        v-model="selectedLog"
        @change="loadLog"
        class="px-4 py-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
      >
        <option value="">Выберите лог...</option>
        <option v-for="log in logs" :key="log.name" :value="log.name">
          {{ log.name }}
        </option>
      </select>
    </div>
    <div class="p-4">
      <div v-if="loading" class="flex items-center justify-center p-8">
        <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
      </div>
      <div v-else-if="error" class="text-red-600 p-4 bg-red-50 rounded">
        {{ error }}
      </div>
      <div v-else-if="logContent" class="log-content">
        <pre
          class="bg-gray-900 text-green-400 p-4 rounded border overflow-x-auto text-xs font-mono max-h-96 overflow-y-auto"
        >{{ logContent }}</pre>
      </div>
      <div v-else class="text-gray-500 text-center p-8">
        Выберите лог для просмотра
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
const { data: logs } = await useFetch('/api/logs/list')
const selectedLog = ref('')
const logContent = ref<string | null>(null)
const loading = ref(false)
const error = ref<string | null>(null)

const loadLog = async () => {
  if (!selectedLog.value) {
    logContent.value = null
    return
  }
  
  loading.value = true
  error.value = null
  
  try {
    const { data, error: fetchError } = await useFetch<string>(`/api/logs/${selectedLog.value}`)
    if (fetchError.value) {
      throw fetchError.value
    }
    logContent.value = data.value || null
  } catch (e: any) {
    error.value = e.message || 'Не удалось загрузить лог'
    logContent.value = null
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.log-content pre {
  font-family: 'Courier New', monospace;
  line-height: 1.5;
}
</style>

