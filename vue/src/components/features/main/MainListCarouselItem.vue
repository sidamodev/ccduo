<template>
  <div class="carousel-item" :class="{ active: isActive }">
    <div class="cards-wrapper">
      <MainListCarouselItemCard v-for="movie in moviesArray" :key="movie.id" :movie="movie" />
    </div>
  </div>
</template>

<script setup>
import MainListCarouselItemCard from './MainListCarouselItemCard.vue';
defineProps({ moviesArray: Array, isActive: Boolean })

// 영화 하나하나 카드가 될 부분
</script>

<style scoped>
.cards-wrapper {
  display: flex;
  justify-content: center;
}
</style>