<template>
  <div id="base">
    <form @submit.prevent="createArticle">
      <div class="form-group">
        <label for="category">말머리</label>
        <select class="m-3" id="category" v-model="category" required>
          <option value="0" disabled>선택해주세요</option>
          <option v-for="opt in store.categories" :key="opt.id" :value="opt.id">{{ opt.name }}</option>
        </select>
      </div>
      
      <div class="form-group">
        <label for="title">제목</label>
        <input class="m-3" type="text" name="" id="title" v-model.trim="title" placeholder="제목을 입력하세요" required>
      </div>
      
    
      <div class="form-group">
        <label for="content">내용</label>
        <textarea class="m-3"  id="content" cols="30" rows="10" v-model.trim="content" placeholder="내용을 입력하세요" required></textarea>
      </div>
        <br>
        <div id="btn">
        <button class="btn btn-secondary">생성</button>
        </div>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useCommunityStore } from '@/stores/community';
import { useRouter } from 'vue-router'
const store = useCommunityStore()
const category = ref(0)
const title = ref(null)
const content = ref(null)
const router = useRouter()

const createArticle = () => {
  store.createArticle(category.value, title.value, content.value)
  router.push({name:'articles'})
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