<template>
    <div id="base">
    <form @submit.prevent="modifyArticle">
      <div class="form-group">
      <label for="category">말머리</label>
        <select class="m-3" name="" id="category" v-model="category">
          <option v-for="opt in store.categories" :key="opt.id"
          :value="opt.id">{{ opt.name }}</option>
        </select>
      </div>
      <div class="form-group">
      <label for="title">제목</label>
      <input class="m-3" type="text" name="" id="title" v-model="title">
      </div>
      <div class="form-group">
      <label for="content">내용</label>
      <textarea class="m-3" id="content" cols="30" rows="10" v-model="content"></textarea>
      </div>
      <button id='btn' class="btn btn-secondary">생성</button>

    </form>
    </div>
</template>

<script setup>
import { useRoute, useRouter } from 'vue-router';
import { ref, onMounted } from 'vue';
import axios from 'axios'
import { useCommunityStore } from '@/stores/community';
import { useAuthStore } from '@/stores/auth';
const store = useCommunityStore()
const authStore = useAuthStore()
const article = ref(null)
const category = ref(null)
const title = ref(null)
const content = ref(null)
const route = useRoute()
const router = useRouter()

const article_pk = route.params.article_pk

const cat = ref(null)
const whatCat = {'자유':1, '정보':2, '추천':3, '질문':4, '감상평':5}



onMounted(() => {

  axios({
    method: 'get',
    url: `http://127.0.0.1:8000/community/${article_pk}/`,
    headers: {
      Authorization: `Token ${authStore.token}`
    }
  })
    .then(res => {
      // article.value = res.data
      // console.log('here')
      // console.log(article.value)
      category.value = whatCat[res.data.category]
      title.value = res.data.title
      content.value = res.data.content
    //   like_cnt.value = res.data.like_users
    })
})

const modifyArticle = () => {
    const FD = new FormData()
    FD.append('title', title.value)
    FD.append('category', category.value)
    FD.append('content', content.value)

    axios({
    method: 'put',
    url: `http://127.0.0.1:8000/community/${article_pk}/`,
    data : FD,
    headers: {
      Authorization: `Token ${authStore.token}`
    }
  })
    .then(res => {
        console.log('수정완료')
        router.push({name:'articleDetail', params:{article_pk:article_pk}})
    //   article.value = res.data
    //   like_cnt.value = res.data.like_users
    })
}

</script>


<style scoped>
#base{
  margin-top: 2%;
  margin-left: 5%;
  display: flex;
  justify-content: center;
}
input{
  margin-top: 2%;
}
#btn{ 
 position:relative;
 left:280px;

}
</style>