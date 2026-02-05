<template>
  <div>
  </div>
</template>

<script setup>
  import { ref } from 'vue'
  import { useMovieStore } from '@/stores/movie';
  const store = useMovieStore()

  const content = ref()
  const rate = ref()

  const modifyComment = (movie_pk, comment_pk) => {
    
    const FD = new FormData()
    FD.append('content', `${content.value}`)
    FD.append('rate', `${rate.value}`)

    axios({
        method: 'put',
        url: `${store.BASE_URL}/movies/${movie_pk}/comment/${comment_pk}/`,
        data: FD,
        headers : {
        Authorization: `Token ${store.token}`
      }
        
    }).then((response) => {
      router.push({name:'main'})
    }).catch((error) => {
        console.log(error)
    })
  }

  const likeComment = (movie_pk, comment_pk) => {

    axios({
        method: 'post',
        url: `${store.BASE_URL}/movies/${movie_pk}/comment/${comment_pk}/like/`,
        headers : {
        Authorization: `Token ${store.token}`
      }
    }).then((response) => {
      router.push({name:'main'})
    }).catch((error) => {
        console.log(error)
    })
  }


</script>

<style scoped></style>