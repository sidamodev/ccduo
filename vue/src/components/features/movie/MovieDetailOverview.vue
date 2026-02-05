<template>
  <div class="d-flex">
    <div class="image-section">
      <img
        class="rounded mt-3"
        :src="`https://image.tmdb.org/t/p/original${movie.poster_path}`"
        width="300px"
        alt="poster-image"
        srcset=""
      />
    </div>

    <body class="row m-3 ms-4">
      <div class="card p-3 w-100">
        <h5 class="mb-3">Information</h5>
        <ul class="info-list">
          <li>개봉일 : {{ movie.release_date }}</li>
          <li>국가 : {{ countries }}</li>
          <li v-if="movie.genre?.length">
            장르 : {{ store.getGenreName(movie.genre).join(', ') }}
          </li>
        </ul>
      </div>
      <div class="card p-3 mt-4 w-100">
        <h5>Overview</h5>
        <p>{{ movie.overview }}</p>
      </div>
    </body>
  </div>
</template>

<script setup>
import { useMovieStore } from '@/stores/movie'
import { computed } from 'vue'

const props = defineProps({
  movie: Object
})

const store = useMovieStore()
const countries = computed(() =>
  props.movie.detail?.production_countries.map((el) => el.name).join(', ')
)
</script>

<style scoped>
.info-list {
  list-style: none;
}
</style>
