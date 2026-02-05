<template>
  <div>
    <Carousel3d class="carousel-main" :height="400" :width="750">
      <Slide v-for="(el, idx) in movie.movieimage_set" :key="idx" :index="idx">
        <img
          :src="`https://image.tmdb.org/t/p/original${el.src}`"
          width="100%"
          :alt="`backdrop-${idx}`"
        />
      </Slide>
    </Carousel3d>
  </div>
</template>

<script setup>
import { Carousel3d } from '@nanoandrew4/vue3-carousel-3d'

const props = defineProps({
  movie: Object
})
</script>

<style scoped></style>
