<template>
  <div class="justify-content-center m-5 mt-4 carousel-main">
    <h3>Best</h3>
    <MainListCarousel :carousel-type="'best'" :movies-array="bestMovieList" />
    <h3 class="mt-5">New Arrivals</h3>
    <MainListCarousel :carousel-type="'new'" :movies-array="newMovieList" />
  </div>
</template>

<script setup>
import apiClient from '@/api/apiClient'
import MainListCarousel from '@/components/features/main/MainListCarousel.vue'
import { onMounted, ref } from 'vue'

const bestMovieList = ref([])
const newMovieList = ref([])

const getMainMovie = () => {
  apiClient({
    method: 'get',
    url: `movies/latest`
  }).then((response) => {
    bestMovieList.value = response.data.best
    newMovieList.value = response.data.new
  })
}

onMounted(() => {
  getMainMovie()
})
</script>

<style scoped></style>
