<template>
  <div class="container-fluid">
    <RouterLink :to="{ name: 'main' }" class="navbar-brand d-flex mx-5" href="#">
      <img src="/brand.png" alt="Logo" width="30rem;" class="d-inline-block align-text-top me-1" />
      ChoiCDuo
    </RouterLink>

    <button
      class="navbar-toggler"
      type="button"
      data-bs-toggle="collapse"
      data-bs-target="#navbarNavAltMarkup"
      aria-controls="navbarNavAltMarkup"
      aria-expanded="false"
      aria-label="Toggle navigation"
    >
      <span class="navbar-toggler-icon"></span>
    </button>

    <!-- nav toggle -->
    <div class="collapse navbar-collapse justify-content-between" id="navbarNavAltMarkup">
      <div class="navbar-nav">
        <div id="container">
          <RouterLink :to="{ name: 'movies' }" class="btn">Movie</RouterLink>
          <RouterLink :to="{ name: 'articles' }" class="btn">Board</RouterLink>
          <RouterLink :to="{ name: 'recommend' }" class="btn">추천</RouterLink>
        </div>
        <!-- Button trigger modal -->
      </div>

      <!-- 로그인시 정보 표시 -->
      <div v-if="!store.isLogin">
        <button type="button" class="btn" data-bs-toggle="modal" data-bs-target="#authModal">
          Login
        </button>
      </div>

      <div v-else>
        <div class="dropdown">
          <button
            class="btn dropdown-toggle"
            type="button"
            data-bs-toggle="dropdown"
            aria-expanded="false"
          >
            {{ store.userInfo.nickname }}님
          </button>
          <ul class="dropdown-menu" style="background-color: black">
            <button @click="goMyCommunity" type="button" class="btn">내가 작성한 글</button>
            <button @click="goMyInfo" type="button" class="btn">내 정보 수정</button>
            <!-- <li><a class="dropdown-item" href="#">Another action</a></li> -->
            <button @click="store.logOut" type="button" class="btn">LogOut</button>
          </ul>
        </div>
      </div>
    </div>
    <div class="d-flex align-items-center mx-5">
      <form @submit.prevent="searchSubmit" class="position-relative d-flex">
        <input
          type="search"
          class="form-control rounded"
          placeholder="Search"
          aria-label="Search"
          aria-describedby="search-addon"
          v-model="searchWord"
        />
        <button type="submit" class="btn position-absolute end-0">
          <i class="fa fa-search"></i>
        </button>
      </form>
    </div>
    <!-- Login Modal -->
    <AuthModal />
  </div>
</template>

<script setup>
import AuthModal from '@/components/features/auth/AuthModal.vue'
import { useAuthStore } from '@/stores/auth'
import { ref } from 'vue'
import { useRouter } from 'vue-router'
const store = useAuthStore()
// const userPk = store.userInfo.pk
const router = useRouter()
// console.log(store.userInfo)
const searchWord = ref(null)

const goMyInfo = () => {
  router.push({ name: 'userSettings', params: { user_pk: store.userInfo.pk } })
}
const goMyCommunity = () => {
  router.push({ name: 'userSettings', params: { user_pk: store.userInfo.pk } })
}

const searchSubmit = () => {
  const keyword = (searchWord.value || '').trim()
  if (!keyword) return
  router.push({ name: 'searchMovie', query: { key: keyword } })
  // searchWord.value = ''
}
</script>

<style scoped>
#container {
  display: flex;
  /* justify-content: center; */
  align-items: center;
}

#dropdown-menu-dark {
  display: flex;
  justify-content: space-around;
}
</style>
