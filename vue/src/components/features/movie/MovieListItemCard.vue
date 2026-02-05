<template>
  <div class="col">
    <RouterLink :to="{ name: 'movieDetail', params: { movie_pk: movie.id } }" class="card">
      <img
        :src="`https://image.tmdb.org/t/p/w500${movie.poster_path}`"
        class="card-img-top"
        alt="..."
      />
      <div class="card-body px-2 py-1">
        <span class="card-top-info">{{ movie.release_date.split('-')[0] }}</span>
        <div v-if="logoImage" class="d-inline product-logo">
          <img :src="logoImage" width="32rem" alt="product-logo" />
        </div>
        <h5 class="card-title">{{ movie.title }}</h5>
        <div class="card-movie-info">
          <div class="card-rating">
            <img
              src="https://www.themoviedb.org/assets/2/v4/logos/v2/blue_square_2-d537fb228cf3ded904ef09b136fe3fec72548ebc1fea3fbbd1ad9e36364db38b.svg"
              alt="tmdb-logo"
              width="20rem"
            />
            <span class="ms-1">{{ movie.vote_average }} / 10</span>
          </div>
          <div class="card-genre-text">{{ genre }}</div>
        </div>
      </div>
    </RouterLink>
  </div>
</template>

<script setup>
import { useMovieStore } from '@/stores/movie'
import { computed } from 'vue'
const movieProp = defineProps({ movie: Object })
const movieStore = useMovieStore()

const genre = movieStore.getGenreName(movieProp.movie.genre).join(', ')
const logoImage = computed(() => {
  const logo_path = movieProp.movie.detail.production_companies.find(
    (el) => !!el.logo_path
  )?.logo_path
  if (!logo_path) return false
  else return `https://image.tmdb.org/t/p/w92/${logo_path}`
})
</script>

<style scoped>
.card {
  text-decoration: none;
  height: 100%;
  border: none;
  border-radius: 0;
  transition: 0.2s;
}

.card:hover {
  box-shadow: 0 0 20px black;
  transform: scale(1.1);
}

.product-logo {
  position: absolute;
  z-index: 0;
  right: 0.5rem;
}

.card-img-top {
  border-radius: 0;
  height: 80%;
}

.card-title {
  position: absolute;
  /* z-index: 1; */
  font-size: medium;
  font-weight: bold;
}

.card-body {
  height: 10rem;
}

.card-movie-info {
  position: absolute;
  bottom: 0.3rem;
}

.card-rating {
  font-size: small;
  color: dark;
}

.card-genre-text {
  font-size: small;
  font-weight: bold;
  color: gray;
}

.card-top-info {
  font-size: small;
  color: gray;
}
</style>
