<template>
  <div id="base">
    <form @submit.prevent="modifyUser">
      <label for="nickname fw-bold">Nickname</label>
      <input
        required
        class="form-control mb-2"
        type="text"
        name="nickname"
        id="nickname"
        v-model="nickname"
      />

      <label for="email fw-bold">Email</label>
      <input class="form-control mb-2" type="text" name="email" id="email" v-model="email" />

      <label for="first_name fw-bold">Firstname</label>
      <input
        class="form-control mb-2"
        type="text"
        name="first_name"
        id="first_name"
        v-model="firstName"
      />

      <label for="last_name fw-bold">Lastname</label>
      <input
        class="form-control mb-2"
        type="text"
        name="last_name"
        id="last_name"
        v-model="lastName"
      />

      <button type="submit" class="mt-2 btn btn-info w-100 mt-5"><strong>변경 완료</strong></button>
    </form>
  </div>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth'
import { ref, onMounted } from 'vue'
import axios from 'axios'

const store = useAuthStore()
const token = store.token

const nickname = ref(null)
const email = ref(null)
const firstName = ref(null)
const lastName = ref(null)

onMounted(() => {
  nickname.value = store.userInfo.nickname
  email.value = store.userInfo.email
  firstName.value = store.userInfo.first_name
  lastName.value = store.userInfo.last_name
})

const modifyUser = () => {
  const FD = new FormData()
  FD.append('email', email.value)
  FD.append('first_name', firstName.value)
  FD.append('last_name', lastName.value)
  FD.append('nickname', nickname.value)

  axios({
    method: 'put',
    url: `${store.API_URL}/accounts/user/`,
    data: FD,
    headers: {
      Authorization: `Token ${token}`
    }
  })
    .then(() => {
      store.getUserInfo()
      alert('변경 완료')
    })
    .catch((error) => console.error(error))
}
</script>

<style scoped></style>
