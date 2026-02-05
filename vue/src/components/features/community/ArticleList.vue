<template>
  <div id="base">
    <h1 class="my-4">게 시 판</h1>
  </div>
  <div>
    <table class="table table-striped table-hover" style="width: 80%">
      <thead>
        <tr>
          <!-- <th>No</th> -->
          <th class="center">말머리</th>
          <th class="ps-3">제목</th>
          <th class="ps-4">작성자</th>
          <th class="center">등록일시</th>
          <th>조회수</th>
          <th>추천수</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(article, idx) in store.articles" :key="idx">
          <td class="center" @click="goArticle(article.id)">{{ article.category }}</td>
          <td @click="goArticle(article.id)">
            <RouterLink :to="{ name: 'articleDetail', params: { article_pk: article.id } }">
              {{ article.title }}
            </RouterLink>
          </td>
          <!-- <td><a v-on:click="fnView(`${row.idx}`)">{{ row.title }}</a></td> -->
          <td>
            <div class="dropdown">
              <button class="btn" type="button" data-bs-toggle="dropdown" aria-expanded="false">
                {{ article.nickname }}
              </button>
              <ul class="dropdown-menu">
                <button class="btn" @click="seeUser(article.user)">작성자 정보 보기</button>
              </ul>
            </div>
          </td>
          <td @click="goArticle(article.id)" class="center">{{ change(article.created_at) }}</td>
          <td @click="goArticle(article.id)" class="ps-4">{{ article.visit }}</td>
          <td @click="goArticle(article.id)" class="ps-4">{{ article.like_users.length }}</td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="cBtn m-5">
    <button class="btn btn-secondary" id="createBtn" v-if="authStore.userInfo">
      <RouterLink :to="{ name: 'articleCreate' }" id="cb">글 생성</RouterLink>
    </button>
  </div>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth'
import { useCommunityStore } from '@/stores/community'
import moment from 'moment'
import { onMounted } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
const authStore = useAuthStore()
const store = useCommunityStore()
const router = useRouter()

onMounted(() => {
  store.getArticles()
})

const change = (time) => {
  return moment(String(time)).format('MM/DD/YYYY hh:mm')
}

const goArticle = (article_pk) => {
  router.push({ name: 'articleDetail', params: { article_pk: article_pk } })
}

const seeUser = (user_pk) => {
  console.log(user_pk)
  router.push({ name: 'userSettings', params: { user_pk: user_pk } })
}
</script>

<style scoped>
#base {
  justify-content: center;
  align-items: center;
  display: flex;
}
a {
  text-decoration: none;
  color: black;
}
.cBtn {
  justify-content: end;
  display: flex;
  position: relative;
  right: 7%;
}
#cb {
  color: white;
}
#createBtn {
  justify-content: end;
  display: flex;
  color: white;
}
table {
  margin-left: 12%;
  margin-right: 5%;
}
.center {
  text-align: center;
}
td:hover {
  cursor: pointer;
}
</style>
