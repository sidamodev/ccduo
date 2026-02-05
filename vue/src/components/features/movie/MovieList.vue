<template>
  <div class="m-5">
    <h2 class="fw-bold">Movies</h2>
    <hr class="border border-black" />
    <div class="container-sm">
      <div class="row justify-content-center">
        <div class="filter-section col-2 d-none d-lg-inline p-1">
          <span class="fw-bold fs-6">Filters</span>
          <hr class="my-2" />
          <div>
            <span class="section-name">개봉일</span>
          </div>
          <hr class="my-2" />
          <div class="filter-genre">
            <span class="section-name d-flex justify-content-between"
              >장르
              <a @click="selectedGenre = []" :class="sectionReset">Reset</a>
            </span>
            <div class="mt-2">
              <div v-for="genre in store.genreList" :key="genre.id" class="genre-check form-check">
                <input
                  class="form-check-input"
                  type="checkbox"
                  :id="genre.id"
                  :value="genre.id"
                  v-model="selectedGenre"
                />
                <label class="form-check-label" :for="genre.id">{{ genre.name }}</label>
              </div>
            </div>
          </div>
          <hr class="my-2" />
        </div>
        <div class="movie-cards col-10">
          <MovieListDropdown @dropdown-sort="(sortKey) => (orderKey = sortKey)" />
          <MovieListItem :movie-list="movieList" />
          <ul class="pagination justify-content-center mt-4">
            <li class="page-item">
              <a
                @click="pageClick(currentPage - 1)"
                class="btn"
                :class="{ 'disabled btn-elided': currentPage === pageRange[0] }"
                href="#"
                aria-label="Previous"
              >
                <span aria-hidden="true"> <i class="fa-solid fa-arrow-left"></i></span>
              </a>
            </li>

            <template v-for="(page, idx) in pageRange" :key="idx">
              <li v-if="page === currentPage" class="page-item" aria-current="page">
                <span class="btn btn-elided disabled">{{ page }}</span>
              </li>
              <li v-else-if="page === '...'" class="page-item">
                <span class="btn btn-elided disabled">{{ page }}</span>
              </li>
              <li v-else class="page-item">
                <a @click="pageClick(page)" class="btn" href="#">{{ page }}</a>
              </li>
            </template>

            <li class="page-item">
              <a
                @click="pageClick(currentPage + 1)"
                class="btn"
                :class="{ 'disabled btn-elided': currentPage === pageRange[pageRange.length - 1] }"
                href="#"
                aria-label="Next"
              >
                <span aria-hidden="true"><i class="fa-solid fa-arrow-right"></i></span>
              </a>
            </li>
          </ul>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import MovieListItem from '@/components/features/movie/MovieListItem.vue'
import MovieListDropdown from '@/components/features/movie/MovieListDropdown.vue'
import { ref, watch, computed, onMounted } from 'vue'
import { useMovieStore } from '@/stores/movie'
import axios from 'axios'
import { useRoute, useRouter } from 'vue-router'

const store = useMovieStore()
const router = useRouter()
const route = useRoute()
const pageRange = ref([])
const currentPage = computed(() => parseInt(route.query.page) || 1)
const parseSelect = (raw) => {
  if (!raw) return []
  if (Array.isArray(raw)) {
    return raw
      .flatMap((val) => String(val).split(','))
      .filter((val) => val)
      .map((val) => parseInt(val))
      .filter((val) => !Number.isNaN(val))
  }
  return String(raw)
    .split(',')
    .filter((val) => val)
    .map((val) => parseInt(val))
    .filter((val) => !Number.isNaN(val))
}
const movieList = ref([])
const orderKey = ref('vote_average')
const selectedGenre = ref([])
const selectedGenreKey = computed(() => selectedGenre.value.join(','))
const sectionReset =
  'section-reset link-secondary link-offset-2 link-underline-opacity-25 link-underline-opacity-100-hover'

const fetchMovieList = () => {
  const params = {
    page: currentPage.value,
    order: orderKey.value
  }
  if (selectedGenre.value.length > 0) {
    params.select = selectedGenre.value.join(',')
  }
  axios({
    method: 'get',
    url: `${store.API_URL}/`,
    params
  })
    .then((response) => {
      movieList.value = response.data.body
      pageRange.value = response.data.pageInfo.elided_range
    })
    .catch((error) => {
      console.error(error)
    })
}

// 쿼리스트링 -> 상태 동기화 및 데이터 로드
watch(
  () => route.query,
  (query) => {
    const nextOrder = query.order || 'vote_average'
    const nextSelect = parseSelect(query.select)
    if (orderKey.value !== nextOrder) orderKey.value = nextOrder
    if (selectedGenreKey.value !== nextSelect.join(',')) selectedGenre.value = nextSelect
    fetchMovieList()
  },
  { immediate: true }
)

// 상태 변경 시 쿼리스트링 갱신
watch([orderKey, selectedGenreKey], ([newOrder, newSelect], [oldOrder, oldSelect]) => {
  if (newOrder === oldOrder && newSelect === oldSelect) return
  const queryOrder = route.query.order || 'vote_average'
  const querySelect = String(route.query.select || '')
  if (queryOrder === newOrder && querySelect === newSelect) return
  router.push({
    name: 'movies',
    query: {
      page: 1,
      order: newOrder,
      select: newSelect || undefined
    }
  })
})

const pageClick = (page) => {
  router.push({
    name: 'movies',
    query: {
      page,
      order: orderKey.value,
      select: selectedGenreKey.value || undefined
    }
  })
}

onMounted(() => {
  fetchMovieList()
})
</script>

<style scoped>
.filter-section {
  font-size: small;
}

.btn {
  border-radius: 0 !important;
}

.btn-elided {
  border: 0;
  color: white;
  background-color: lightgray;
}

.section-name {
  font-size: medium;
  font-weight: bold;
}

.section-reset {
  font-size: small;
  font-weight: lighter;
  text-decoration: underline;
}

.form-check-input {
  border-radius: 0 !important;
}

.section-reset,
.genre-check > * {
  cursor: pointer !important;
}

.genre-check {
  font-size: medium;
}
</style>
