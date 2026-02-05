<template>
  <div class="row row-cols-1 row-cols-sm-2 row-cols-lg-3 row-cols-xxl-4 g-5">
    <MovieListItemCard v-for="movie in movieList" :key="movie.id" :movie="movie" />
  </div>
</template>

<script setup>
import MovieListItemCard from '@/components/features/movie/MovieListItemCard.vue'
defineProps({ movieList: Array })
</script>

<style scoped></style>
