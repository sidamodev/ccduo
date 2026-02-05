<template>
  <div @click="toDetail" class="card">
    <img
      :src="`https://image.tmdb.org/t/p/w500${movie.poster_path}`"
      :alt="movie.title + ' Poster'"
    />
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const prop = defineProps({ movie: Object })
const router = useRouter()
const toDetail = () => {
  router.push({ name: 'movieDetail', params: { movie_pk: prop.movie.id } })
}
</script>

<style scoped>
.card img {
  width: 100%;
  height: 100%;
}

.card {
  margin: 0 2vw;
  width: 15vw;
  height: 32vh;
  transition: 0.3s;
  box-shadow: 2px 6px 8px 0 rgba(22, 22, 26, 0.18);
  border: none;
  border-radius: 0;
  cursor: pointer;
}

.card:hover {
  box-shadow: 4px black;
  transform: scale(1.2);
}
</style>
