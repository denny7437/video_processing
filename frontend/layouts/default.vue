<template>
  <div class="min-h-screen bg-gray-50 text-gray-900">
    <nav class="bg-white shadow-sm border-b">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between h-16">
          <div class="flex">
            <NuxtLink to="/" class="flex items-center px-2 py-2 text-xl font-bold text-blue-600">
              Video Processing HW
            </NuxtLink>
          </div>
          <div class="flex space-x-4">
            <NuxtLink
              to="/hw1"
              class="flex items-center px-3 py-2 rounded-md text-sm font-medium text-gray-700 hover:bg-gray-100"
              active-class="bg-blue-50 text-blue-600"
            >
              HW1
            </NuxtLink>
            <NuxtLink
              to="/hw2"
              class="flex items-center px-3 py-2 rounded-md text-sm font-medium text-gray-700 hover:bg-gray-100"
              active-class="bg-blue-50 text-blue-600"
            >
              HW2
            </NuxtLink>
          </div>
        </div>
      </div>
    </nav>
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <slot />
    </main>
  </div>
</template>

