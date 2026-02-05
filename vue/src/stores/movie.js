import { ref, computed } from 'vue'
import { defineStore } from 'pinia'
import { genresObject } from './genres'
import { useAuthStore } from './auth'
import apiClient from '@/api/apiClient'

export const useMovieStore = defineStore('movie', () => {
  const API_URL = `${import.meta.env.VITE_API_URL}/movies`
  const store = useAuthStore()
  const token = computed(() => store.token)
  const genreList = genresObject
  const genreSelected = ref([])

  // 장르 ID -> 장르 이름 배열
  const getGenreName = (genreIdArray) =>
    (genreIdArray || [])
      .map((genId) => genresObject.find((genObj) => (genObj.id === genId ? true : false)))
      .filter((genObj) => !!genObj)
      .map((genObj) => genObj.name)

  const getMovie = (movie_pk) => {
    return apiClient({
      method: 'get',
      url: `/movies/${movie_pk}/`
    })
  }

  const getComment = (movie_pk) => {
    apiClient({
      method: 'get',
      url: `/movies/${movie_pk}/comment/`,
      headers: {
        Authorization: `Token ${token.value}`
      }
    }).then((response) => {
      console.log(response)
    })
  }

  const createComment = (movie_pk) => {
    apiClient({
      method: 'post',
      url: `/movies/${movie_pk}/comment/`,
      data: {
        content,
        rate
      },
      headers: {
        Authorization: `Token ${token.value}`
      }
    }).then((response) => {
      console.log(response)
    })
  }

  const deleteComment = (movie_pk, comment_pk) => {
    apiClient({
      method: 'delete',
      url: `/movies/${movie_pk}/comment/${comment_pk}/`,
      headers: {
        Authorization: `Token ${token.value}`
      }
    }).then((response) => {
      console.log(response)
    })
  }

  return {
    API_URL,
    genreList,
    genreSelected,
    getGenreName,
    getMovie,
    getComment,
    createComment,
    deleteComment
  }
})
