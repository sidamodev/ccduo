<template>
  <div v-if="store.userData" class="mx-5">
    <h4 class="my-4">작성한 글</h4>
    <table class="table table-striped block table-hover">
      <thead>
        <tr>
          <th>말머리</th>
          <th>제목</th>
          <th>등록일시</th>
          <th>조회수</th>
          <th>추천수</th>
        </tr>
      </thead>
      <tbody>
        <tr
          v-for="article in store.userData.article_set"
          @click="goArticle(article.id)"
          :key="article.id"
        >
          <td>{{ article.category }}</td>
          <td>{{ article.title }}</td>
          <td>{{ change(article.created_at) }}</td>
          <td>{{ article.visit }}</td>
          <td>{{ article.like_users.length }}</td>
        </tr>
      </tbody>
    </table>
    <br />
    <h4 class="my-4">작성한 댓글</h4>
    <table class="table table-striped block table-hover">
      <thead>
        <tr>
          <th>제목</th>
          <th>댓글 내용</th>
        </tr>
      </thead>
      <tbody>
        <tr
          v-for="comment in store.userData.comment_set"
          @click="goArticle(comment.article)"
          :key="comment.id"
        >
          <td>{{ comment.article_title }}</td>
          <td>{{ comment.content }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import moment from 'moment'

const store = useAuthStore()
const router = useRouter()

const change = (date) => moment(String(date)).format('MM/DD/YYYY hh:mm')

const goArticle = (articleId) => {
  router.push({ name: 'articleDetail', params: { article_pk: articleId } })
}
</script>

<style scoped></style>
