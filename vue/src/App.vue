<template>
  <div class="main-app">
    <nav class="navbar bg-black border-bottom navbar-expand-md border-body" data-bs-theme="dark">
      <NavBar />
    </nav>
    <RouterView :key="route.path" />
  </div>
</template>

<script setup>
import NavBar from '@/components/layout/NavBar.vue'
import { useRoute } from 'vue-router'
const route = useRoute()
</script>

<style>
* {
  font-family: 'Space Grotesk';
}
</style>
