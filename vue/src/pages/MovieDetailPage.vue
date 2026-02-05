<template>
  <div v-if="movie" class="detail-main container border py-3 px-4 my-5">
    <header class="d-flex justify-content-between">
      <h2 class="fw-bold">{{ movie.title }}</h2>
      <div class="btn-group-vertical" role="group" aria-label="radio toggle button group">
        <input
          v-model="currentView"
          value="overview"
          type="radio"
          class="btn-check"
          name="vbtn-radio"
          id="vbtn-radio1"
          autocomplete="off"
        />
        <label class="btn btn-outline-secondary" for="vbtn-radio1">개요</label>
        <input
          v-model="currentView"
          value="backdrop"
          type="radio"
          class="btn-check"
          name="vbtn-radio"
          id="vbtn-radio2"
          autocomplete="off"
        />
        <label class="btn btn-outline-secondary" for="vbtn-radio2">이미지</label>
      </div>
    </header>
    <div class="d-flex">
      <MovieDetailOverview v-if="currentView === 'overview'" :movie="movie" />
      <MovieDetailBackdrop v-if="currentView === 'backdrop'" :movie="movie" />
    </div>
  </div>

  <div class="container my-4">
    <h2>Related Movies</h2>
    <div class="row row-cols-6 g-4 my-5">
      <div v-for="movie in similarMovies" class="col" :key="movie.id">
        <RouterLink :to="{ name: 'movieDetail', params: { movie_pk: movie.id } }">
          <div class="movie-card card h-100" style="border-color: white">
            <img
              class="h-100"
              :src="`https://image.tmdb.org/t/p/original${movie?.poster_path}`"
              :alt="movie.title + ' Poster'"
            />
          </div>
        </RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useMovieStore } from '@/stores/movie'
import axios from 'axios'
import { onMounted, ref } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import MovieDetailOverview from '@/components/features/movie/MovieDetailOverview.vue'
import MovieDetailBackdrop from '@/components/features/movie/MovieDetailBackdrop.vue'

const movieStore = useMovieStore()
const route = useRoute()
const movie = ref(null)
const similarMovies = ref([])
const currentView = ref('overview')

const loadMovie = () => {
  movieStore
    .getMovie(route.params.movie_pk)
    .then((response) => {
      movie.value = response.data
    })
    .catch((error) => console.log(error))

  const options = {
    method: 'GET',
    url: `https://api.themoviedb.org/3/movie/${route.params.movie_pk}/recommendations?language=ko-KR`,
    headers: {
      accept: 'application/json',
      Authorization:
        'Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiI3OTBlYmQwOWVkYjU5NzQzYWExOGRjOGZlMGU3NDZjNCIsInN1YiI6IjY2Mjc1M2MzMmRkYTg5MDE0OWUwYzYzYyIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.B5CFfrqRKeQQR7B9jIpblC1iwuLz6HJb0zuuyn3aUdo'
    }
  }

  axios
    .request(options)
    .then(function (response) {
      console.log(response.data)
      similarMovies.value = response.data.results
    })
    .catch(function (error) {
      console.error(error)
    })
}

onMounted(() => {
  loadMovie()
})
// watch(route.params.movie_pk, () => {
//   loadMovie()
// })
</script>

<style scoped>
.detail-main {
  height: 40rem;
  justify-content: center;
}

.btn-group-vertical > .btn {
  /* position: absolute;
  right: 0; */
  width: 5rem;
  /* align-self: center; */
  border-radius: 0;
}

.movie-card {
  text-decoration: none;
  height: 100%;
  border: none;
  border-radius: 0;
  transition: 0.2s;
}

.movie-card:hover {
  box-shadow: 0 0 20px black;
  transform: scale(1.1);
}
</style>
