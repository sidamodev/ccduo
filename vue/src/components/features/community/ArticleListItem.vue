<template>
  <div>
    <RouterLink :article="article">
      <img :src="article.poster_path" alt="">
    </RouterLink>
  </div>
</template>

<script setup>
import { RouterLink} from 'vue-router'

const movie = defineProps({
  movie : Object
})
</script>

<style scoped></style>