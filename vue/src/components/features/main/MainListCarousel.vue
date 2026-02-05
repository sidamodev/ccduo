<template>
  <div :id="carouselType" class="carousel slide" data-bs-ride="carousel">
    <div class="carousel-inner">
      <!-- 시작 시 첫 페이지 active로 지정 -->
      <MainListCarouselItem
        v-for="i in 3"
        :key="i"
        :is-active="i === 1 ? true : false"
        :movies-array="moviesArray.slice(cardNum * (i - 1) + 1, cardNum * i + 1)"
      />
    </div>
    <a
      class="carousel-control-prev"
      :data-bs-target="`#${carouselType}`"
      role="button"
      data-bs-slide="prev"
    >
      <span class="carousel-control-prev-icon" aria-hidden="true"></span>
      <span class="sr-only">Previous</span>
    </a>
    <a
      class="carousel-control-next"
      :data-bs-target="`#${carouselType}`"
      role="button"
      data-bs-slide="next"
    >
      <span class="carousel-control-next-icon" aria-hidden="true"></span>
      <span class="sr-only">Next</span>
    </a>
  </div>
</template>

<script setup>
import MainListCarouselItem from '@/components/features/main/MainListCarouselItem.vue'
defineProps({ moviesArray: Array, carouselType: String })
const cardNum = 6

// 영화 하나하나 카드가 될 부분
</script>

<style scoped>
.carousel-inner {
  padding: 1em;
}

.carousel-control-prev,
.carousel-control-next {
  background-color: #e1e1e1;
  width: 5vh;
  height: 5vh;
  border-radius: 50%;
  top: 50%;
  transform: translateY(-50%);
}
</style>
