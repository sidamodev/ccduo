<template>
  <div id="base">
    <form class="mt-3" @submit.prevent="modifyPassword">
      <label for="password1 fw-bold">비밀번호</label>
      <input
        class="form-control mb-2"
        type="password"
        name="password1"
        id="password1"
        v-model="new_password1"
      />

      <label for="password2 fw-bold">비밀번호 확인</label>
      <input
        class="form-control mb-2"
        type="password"
        name="password2"
        id="password2"
        v-model="new_password2"
      />

      <button type="submit" class="mt-2 btn btn-secondary w-100">변경</button>
    </form>
    <!-- <ul v-for="error in errors">
      <li>{{ error }}</li>
    </ul> -->
  </div>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth'
import { ref } from 'vue'
import axios from 'axios'

const store = useAuthStore()
const token = store.token

const new_password1 = ref(null)
const new_password2 = ref(null)
const errors = ref(null)

const modifyPassword = () => {
  axios({
    method: 'post',
    url: `${store.API_URL}/accounts/password/change/`,
    data: {
      new_password1: new_password1.value,
      new_password2: new_password2.value
    },
    headers: {
      Authorization: `Token ${token}`
    }
  })
    .then(() => {
      alert('비밀번호 변경 완료')
    })
    .catch((error) => {
      errors.value = error.response.data.new_password2
    })
}
</script>

<style scoped></style>
