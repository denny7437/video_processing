<template>
  <div class="image-output">
    <div v-if="loading" class="flex items-center justify-center p-8">
      <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
    </div>
    <div v-else-if="error" class="text-red-600 p-4 bg-red-50 rounded">
      {{ error }}
    </div>
    <img
      v-else
      :src="imageUrl"
      :alt="alt"
      class="w-full h-auto rounded-lg shadow-lg"
      @error="handleError"
    />
  </div>
</template>

<script setup lang="ts">
const props = defineProps<{
  hw: string
  task: string
  variant?: string
  method?: string
  alt?: string
}>()

const imageUrl = computed(() => {
  let url = `/api/outputs/${props.hw}/${props.task}`
  const params = new URLSearchParams()
  if (props.variant) params.append('variant', props.variant)
  if (props.method) params.append('method', props.method)
  const query = params.toString()
  return query ? `${url}?${query}` : url
})

const loading = ref(true)
const error = ref<string | null>(null)

const handleError = () => {
  loading.value = false
  error.value = 'Не удалось загрузить изображение'
}

watch(imageUrl, () => {
  loading.value = true
  error.value = null
  const img = new Image()
  img.onload = () => {
    loading.value = false
  }
  img.onerror = () => {
    handleError()
  }
  img.src = imageUrl.value
}, { immediate: true })
</script>

