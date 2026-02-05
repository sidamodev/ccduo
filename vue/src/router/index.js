import SearchList from '@/components/common/SearchList.vue'
import ArticleDetail from '@/components/features/community/ArticleDetail.vue'
import ArticleModify from '@/components/features/community/ArticleModify.vue'
import ArticleCreatePage from '@/pages/ArticleCreatePage.vue'
import ArticlePage from '@/pages/ArticlePage.vue'
import MainPage from '@/pages/MainPage.vue'
import MovieDetailPage from '@/pages/MovieDetailPage.vue'
import MovieListPage from '@/pages/MovieListPage.vue'
import GptRecommendPage from '@/pages/GptRecommendPage.vue'
import UserSettingsPage from '@/pages/UserSettingsPage.vue'
import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'main',
      component: MainPage
    },
    {
      path: '/movies',
      name: 'movies',
      component: MovieListPage
    },
    {
      path: '/movies/:movie_pk',
      name: 'movieDetail',
      component: MovieDetailPage
    },
    {
      path: '/articles',
      name: 'articles',
      component: ArticlePage
    },
    {
      path: '/articles/:article_pk',
      name: 'articleDetail',
      component: ArticleDetail
    },
    {
      path: '/articles/create',
      name: 'articleCreate',
      component: ArticleCreatePage
    },
    {
      path: '/articles/:article_pk/modify',
      name: 'articleModify',
      component: ArticleModify
    },
    {
      path: '/user/:user_pk',
      name: 'userSettings',
      component: UserSettingsPage
    },
    {
      path: '/movies/search',
      name: 'searchMovie',
      component: SearchList
    },
    {
      path: '/movies/recommend',
      name: 'recommend',
      component: GptRecommendPage
    }
  ]
})

export default router
