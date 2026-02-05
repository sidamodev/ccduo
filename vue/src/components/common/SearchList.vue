<template>
  <div class="justify-content-center m-5 mt-4 carousel-main">
    <h3 class="my-5"><strong>{{ searchWord }}</strong> <span class="mx-3"> 검색 결과 <span id="get">({{ movieList.length
          }})</span></span></h3>
    <div class="row row-cols-1 row-cols-sm-2 row-cols-lg-3 row-cols-xxl-4 g-5" id="container">
      <div class="col" v-for="movie in movieList" :key="movie.id">
        <RouterLink
          style="text-decoration: none;"
          :to="{ name: 'movieDetail', params: { movie_pk: movie.id } }"
          class="card h-100">
          <img :src="`https://image.tmdb.org/t/p/w500${movie.poster_path}`" class="card-img-top h-100" alt="...">
          <div class="card-body px-2 py-1 ">
            <span class="card-top-info">{{ movie.release_date ? movie.release_date.split('-')[0] : '' }}</span>
            <h5 class="card-title">{{ movie.title }}</h5>
            <div class="card-movie-info">
              <div class="card-rating">
                <img
                  src="https://www.themoviedb.org/assets/2/v4/logos/v2/blue_square_2-d537fb228cf3ded904ef09b136fe3fec72548ebc1fea3fbbd1ad9e36364db38b.svg"
                  alt="tmdb-logo" width="20rem">
                <span class="ms-1">{{ movie.vote_average }} / 10</span>
              </div>
              <div class="card-genre-text">
                {{ movieStore.getGenreName(movie.genre).join(', ') }}
              </div>
            </div>
          </div>
        </RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch, computed } from 'vue';
import axios from 'axios';
import { useMovieStore } from '@/stores/movie';
import { useRoute } from 'vue-router';

const movieList = ref([])
const route = useRoute()
const movieStore = useMovieStore()
const searchWord = ref('')

watch(computed(() => route.query.key), () => {
  searchCall()
})

const searchCall = () => {
  searchWord.value = (route.query.key || '').trim()
  if (!searchWord.value) {
    movieList.value = []
    return
  }
  axios({
    method: 'get',
    url: `http://127.0.0.1:8000/movies/search/${searchWord.value}/`,     // 검색
  })
    .then(res => {
      console.log(res.data)
      movieList.value = res.data
    })
}

onMounted(() => {
  searchCall()
})

</script>

<style scoped>
#container {
  margin-left: 10%;
  margin-right: 10%;
}

h3 {
  text-align: center;
}

#get {
  position: relative;
  bottom: 4px;
}
</style>
