<template>
  <div :class="baseColor === true ? 'baseB' : 'baseW'">

    <div class="container">
      <div v-if="show" class="row row-cols-3 my-5">
        <div v-for="movie in results" class="col" :key="movie.id">
          <RouterLink :to="{ name: 'movieDetail', params: { movie_pk: movie.id } }">
            <div class="card h-100" style="border-color: white;">
              <img class="h-100" :src="`https://image.tmdb.org/t/p/original${movie?.poster_path}`"
                :alt="movie.title + ' Poster'" />
            </div>
          </RouterLink>
        </div>
      </div>

      <div v-else class="row row-cols-5">
        <div v-for="(movie, index) in randoms" class="col" :key="movie.id">
          <div class="card h-100 my-5" @click="getRandom(index)">
            <img :class="movie.selected ? 'selected' : none" class="h-100"
              :src="`https://image.tmdb.org/t/p/original${movie?.poster_path}`" :alt="movie.title + ' Poster'" />

          </div>
        </div>
      </div>

    </div>
    <div v-if="results.length === 0">
      <h2 style="color: black;">{{ none }}</h2>
    </div>
  </div>

  <button v-if="show" @click="resetPage" id="btn" class="btn btn-primary"
    style="height: 6%; width: 10%; font-size: large;"><strong>다시하기</strong></button>
  <button v-else @click="getGPTResponse" id="btn" class="btn" :class="cntBool ? 'btn-danger' : 'btn-warning'"
    style="height: 6%; width: 10%; font-size: large;"><strong>{{ cnt }} / 3
      추천 받기</strong></button>


  <div class="toast-container position-fixed top-50 start-50 translate-middle p-3">
    <div id="liveToast" class="toast opacity-75" role="alert" aria-live="assertive" aria-atomic="true"
      ref="toastLiveExample">
      <div class="toast-header">
        <h3 class="me-auto">더 이상 고를 수 없습니다</h3>
      </div>
    </div>
  </div>
  <!-- <InfiniteLoading @infinite="loadData"/> -->

</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import axios from 'axios'
import { RouterLink } from 'vue-router'
import { Toast } from 'bootstrap'
import apiClient from '@/api/apiClient'

import InfiniteLoading from "v3-infinite-loading";
import "v3-infinite-loading/lib/style.css"; //required if you're not going to override default slots


const result = ref(null)
const results = ref([])
const none = ref(null)
const randoms = ref([])
const cnt = ref(0)
const selectedRandoms = ref([])
const show = ref(false)
const baseColor = ref(true)
const toastLiveExample = ref(null)

const loadData = () => {

}

let toastBootstrap = null
onMounted(() => {
  toastBootstrap = new Toast(toastLiveExample.value)
})

const getRandom = (idx) => {
  let unique = true
  for (const m of selectedRandoms.value) {
    if (m === randoms.value[idx].title) {
      unique = false
    }
  }

  if (unique === false) {
    selectedRandoms.value.splice(selectedRandoms.value.indexOf(randoms.value[idx].title), 1)
    console.log(selectedRandoms.value.indexOf(randoms.value[idx].title))
    randoms.value[idx].selected = false
    cnt.value -= 1
  } else {
    if (cnt.value === 3) {
      toastBootstrap.show()

    } else {
      selectedRandoms.value.push(randoms.value[idx].title)
      randoms.value[idx].selected = true
      cnt.value += 1
    }
  }
}


const cntBool = computed(() => {
  if (cnt.value == 3) {
    return true
  } else {
    return false
  }
})

const getGPTResponse = async () => {
  show.value = true
  none.value = ''
  baseColor.value = false

  try {
    const response = await apiClient({
      method: 'post',
      url: '/movies/recommend/',
      data: { selected: selectedRandoms.value }
    })
    result.value = response.data.results || []
    findMovie()
  } catch (error) {
    console.log('chatGPT: 🚨 에러가 발생했습니다.')
  }
}


const findMovie = () => {

  for (let i = 0; i < result.value.length; i++) {
    apiClient({
      method: 'get',
      url: '/movies/tmdb/search/',
      params: { query: result.value[i] }
    }).then(function (response) {

        console.log(response.data);
        if (response.data.results.length > 0) {
          results.value.push(response.data.results[0])
        }
        if (results.value.length === 0) {
          none.value = '죄송합니다. 해당하는 영화가 없습니다'
        }
      })
      .catch(function (error) {
        console.error(error);
      })
  }

}

onMounted(() => {
  apiClient({
    method: 'get',
    url: '/movies/random/'
  }).then((response) => {
    console.log('랜덤 뱓기 시작')
    console.log(response.data)
    randoms.value = response.data
  })
})

const resetPage = () => {

  apiClient({
    method: 'get',
    url: '/movies/random/'
  }).then((response) => {
    console.log('랜덤 뱓기 시작')
    console.log(response.data)
    randoms.value = response.data
    results.value = []
    selectedRandoms.value = []
    show.value = false
    cnt.value = 0
    baseColor.value = true
  })
}


</script>

<style scoped>
.card {
  height: 200px;
  cursor: pointer;
  padding: 0%;
  margin: 0%;
  border-color: transparent;
  background-color: black;
}

#btn {
  position: fixed;
  bottom: 30px;
  left: 45%;
}

.selected {
  filter: brightness(30%)
}

/* .toast-header{
  display: flex;
  justify-content: center;
  align-items: center;
}  */
.toast-header {
  /* background-color: rgba(255,255,255,0.5);  요소를 반투명 처리 해준 후 */
  backdrop-filter: blur(15px);
  box-shadow: 2px 7px 15px 8px rgba(0, 0, 0, 0.3);
}

#liveToast {
  text-align: center;
}

.baseB {
  background-color: black;
}

.baseW {
  background-color: white;
}

h2 {
  text-align: center;
}
</style>
