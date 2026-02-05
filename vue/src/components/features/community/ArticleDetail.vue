<template>
  <div id="base">

    <h3 class="my-5">[{{ article.category }}] {{ article.title }}</h3>

    <p>작성자 : {{ article.user }} &nbsp; 조회수 : {{ article.visit }} &nbsp; 추천수: {{ article.like_users }}</p>
    <p>{{ article.content }}</p>
    <div id="likeBtn">
      <button class='btn' @click="likeArticle(route.params.article_pk)" style="font-size: 25px;"> 추천 <i
          class="fa-solid fa-thumbs-up" height="100px"></i></button>
    </div>

    <div v-if="article.user === authStore.userInfo?.username" id="btnSet">
      <button class='btn btn-outline-secondary' @click="goModify">수정</button>
      <button class='btn btn-outline-secondary' @click="deleteArticle">삭제</button>
    </div>
    <hr>
    <template v-if="article.comment_set?.length">
      <div v-for="comment in article.comment_set" :key="comment.id">
        <p v-if="(mBool != comment.id)">{{ comment.user }} - {{ comment.content }} <span
            v-show="(authStore.userInfo?.username == comment.user)"> <button class='btn btn-outline-secondary'
              @click="modifyBool(comment.id, comment.content)">댓글 수정</button>
            <button class='btn btn-outline-secondary' @click="deleteComment(comment)">댓글 삭제</button> </span></p>
        <form v-else @submit.prevent="modifyComment(comment)">
          <label for="content">댓글 </label>
          <input type="text" name="" id="content" v-model="modifyContent" required>
          <input type="submit" value="댓글 수정">
        </form>
      </div>
    </template>
    <p v-else>댓글이 없습니다.</p>
    <hr>

    <form @submit.prevent="createComment" id="commentForm">
      <label for="content">댓글</label>
      <input type="text" name="" id="content" v-model="content" style="height: 37px;">
      <button class='btn btn-outline-secondary' type="submit">댓글 생성</button>
    </form>


    <div class="toast-container position-fixed top-20 start-50 translate-middle p-3">
      <div id="liveToast" class="toast opacity-75" role="alert" aria-live="assertive" aria-atomic="true"
        ref="toastLiveExample">
        <div class="toast-header">
          <h3 class="me-auto">로그인 해주세요</h3>
        </div>
      </div>
    </div>
  </div>

</template>

<script setup>
import apiClient from '@/api/apiClient';
import { useAuthStore } from '@/stores/auth';
import { Toast } from 'bootstrap';
import { onMounted, ref } from 'vue';
import { useRoute, useRouter } from 'vue-router';

// import router from '@/router';

const authStore = useAuthStore()
const route = useRoute()
const router = useRouter()
const content = ref(null)
const article = ref([])
const article_pk = route.params.article_pk
const mBool = ref(false)
const modifyContent = ref(null)
const toastLiveExample = ref(null)


let toastBootstrap = null
onMounted(() => {
  toastBootstrap = new Toast(toastLiveExample.value)
})


const getArticle = () => {
  apiClient({
    method: 'get',
    url: `/community/${article_pk}/`,
  })
    .then(res => {
      article.value = res.data
      console.log(res)
    })

}

const deleteArticle = () => {
  apiClient({
    method: 'delete',
    url: `/community/${article_pk}/`,
    headers: {
      Authorization: `Token ${authStore.token}`
    }
  })
    .then(res => {
      window.alert('게시글 삭제')
      router.push({ name: 'articles' })
    })
}

const goModify = () => {
  router.push({ name: 'articleModify', params: { article_pk: article_pk } })
}

const createComment = () => {
  apiClient({
    method: 'post',
    url: `/community/${route.params.article_pk}/comment/`,
    data: {
      content: content.value
    },
    headers: {
      Authorization: `Token ${authStore.token}`
    }
  })
    .then(res => {
      getArticle()
      content.value = ''
      console.log(res)
    })
}

const deleteComment = (comment) => {
  apiClient({
    method: 'delete',
    url: `/community/${article_pk}/comment/${comment.id}/`,
    headers: {
      Authorization: `Token ${authStore.token}`
    }
  })
    .then(res => {
      getArticle()
    })
}

const modifyBool = (comment_pk, content) => {    // 수정 버튼 눌렀을때, v-if로 form나오게
  mBool.value = comment_pk
  modifyContent.value = content
}

const modifyComment = (comment) => {
  const FD = new FormData()
  FD.append('content', modifyContent.value)
  apiClient({
    method: 'put',
    url: `/community/${article_pk}/comment/${comment.id}/`,    // 댓글 수정
    headers: {
      Authorization: `Token ${authStore.token}`
    },
    data: FD
  })
    .then(res => {
      mBool.value = false
      getArticle()

    })
}

const likeArticle = function (article_pk) {
  if (authStore.userInfo) {
    apiClient({
      method: 'post',
      url: `/community/${article_pk}/like/`,  // 좋아요 기능
      headers: {
        Authorization: `Token ${authStore.token}`
      }
    })
      .then(res => {
        getArticle()
      }
      )
  } else {
    toastBootstrap.show()
    // window.alert('로그인 해주세요')
  }
}

onMounted(() => {
  apiClient({
    method: 'post',
    url: `/community/${article_pk}/visit/`,     // 마운트 될때만 조회수 증가
    // headers : {
    //   Authorization: `Token ${token}`
    // }
  })
    .then(res => {
      getArticle()
    })
}
)
</script>

<style scoped>
#base {
  /* display: flex; */
  margin-left: 25%;
  margin-right: 25%;
  justify-content: center;
  align-items: center;

}

#btnSet {
  text-align: right;
}

#likeBtn {
  text-align: center;
}

#content {
  margin-left: 10px;
  margin-right: 10px;
}

#commentForm {
  align-items: center;
  display: flex;
}

hr {
  margin-top: 30px;
  margin-bottom: 30px;
}
</style>
