import { ref, computed } from 'vue'
import { defineStore } from 'pinia'
import { useRouter } from 'vue-router'
import apiClient from '@/api/apiClient'

export const useAuthStore = defineStore(
  'auth',
  () => {
    const token = ref(null)
    const router = useRouter()
    const API_URL = `${import.meta.env.VITE_API_URL}`
    const userInfo = ref(null)
    const userData = ref(null)
    const signUp = (payload) => {
      const username = payload.get('registerUserName')
      const password1 = payload.get('password1')
      const password2 = payload.get('password2')
      const nickname = payload.get('nickname')
      const signUpPromise = apiClient({
        method: 'post',
        url: `/accounts/signup/`,
        data: {
          username,
          password1,
          password2,
          nickname
        }
      }).then(() => {
        console.log('회원가입 완료')
        const loginFormData = new FormData()
        loginFormData.append('loginUserName', username)
        loginFormData.append('password', password1)
        logIn(loginFormData)
        router.push({ name: 'main' })
      })
      return signUpPromise
    }

    const logIn = (payload) => {
      const username = payload.get('loginUserName')
      const password = payload.get('password')
      const loginPromise = apiClient({
        method: 'post',
        url: `/accounts/login/`,
        data: {
          username,
          password
        }
      }).then((response) => {
        token.value = response.data.key
        getUserInfo()
      })
      return loginPromise
    }

    const logOut = () => {
      apiClient({
        method: 'post',
        url: `/accounts/logout/`
      })
        .then((response) => {
          token.value = null
          userInfo.value = null
          router.push({ name: 'main' })
        })
        .catch((error) => {
          console.log(error)
        })
    }

    const getUserInfo = () => {
      apiClient({
        method: 'get',
        url: `/accounts/user/`,
        headers: {
          Authorization: `Token ${token.value}`
        }
      })
        .then((response) => {
          userInfo.value = response.data
        })
        .catch((error) => {
          console.log(error)
        })
    }

    const getUserData = (pk) => {
      apiClient({
        method: 'get',
        url: `/community/user/${pk}/`,
        headers: {
          Authorization: `Token ${token.value}`
        }
      })
        .then((response) => {
          userData.value = response.data
        })
        .catch((error) => {
          console.log(error)
        })
    }

    const isLogin = computed(() => (!token.value ? false : true))

    return {
      token,
      API_URL,
      signUp,
      logIn,
      logOut,
      isLogin,
      userInfo,
      userData,
      getUserInfo,
      getUserData
    }
  },
  { persist: true }
)
