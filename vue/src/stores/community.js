import { ref, computed } from 'vue'
import { defineStore } from 'pinia'
import { useAuthStore } from './auth'
import apiClient from '@/api/apiClient'

export const useCommunityStore = defineStore('community', () => {


  const store = useAuthStore()
  const token = computed(() => store.token)
  const API_URL = '/community'
  
  const articles= ref(null)
  const categories = ref(null)
 
  const getArticles = () => {
  apiClient({
    method: 'GET',
    url: `${API_URL}/`,
   })
   .then(function (response) {
     articles.value = response.data
   })
  }

   apiClient({
    method: 'GET',
    url: `${API_URL}/category/`,
   })
   .then(function (response) {
     categories.value = response.data
   })


   const createArticle = function (category, title, content) {
    apiClient({
      method: 'post',
      url:  `${API_URL}/`,
      data: {
        category, title, content
      },
      headers : {
        Authorization: `Token ${store.token}`
      }
    })
    .then(res => {
      console.log(res)
    })
  }


  const getComment = function (article_pk) {
    apiClient({
      method: 'get',
      url: `${API_URL}/${article_pk}/comment/`,
      headers : {
        Authorization: `Token ${store.token}`
      }
    })
    .then(res => {
      return res.data
    })
  }


  const createComment = function (article_pk, content) {
    apiClient({
      method: 'post',
      url:  `${API_URL}/${article_pk}/comment/`,
      data: {
        content
      },
      headers : {
        Authorization: `Token ${store.token}`
      }
    })
    .then(res => {
      console.log(res)
    })
  }

  const deleteComment = function (article_pk, comment_pk) {
    apiClient({
      method: 'delete',
      url:  `${API_URL}/${article_pk}/comment/${comment_pk}/`,
      headers : {
        Authorization: `Token ${store.token}`
      }
    })
    .then(res => {
      console.log(res)
    })
  }

 
  

  return { articles,categories, createArticle, getComment, createComment, deleteComment,getArticles }
})
