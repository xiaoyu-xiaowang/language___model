import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    redirect: '/login'
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/LoginOnly.vue')
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/RegisterOnly.vue')
  },
  {
    path: '/transfer',
    name: 'Transfer',
    component: () => import('../views/Transfer.vue')
  },
  {
    path: '/live-stream',
    name: 'LiveStream',
    component: () => import('../views/LiveStream.vue')
  },
  {
    path: '/dictionary',
    name: 'Dictionary',
    component: () => import('../views/Dictionary.vue')
  },
  {
    path: '/api-test',
    name: 'ApiTest',
    component: () => import('../views/ApiTest.vue')
  },
  {
    path: '/auxiliary',
    name: 'Auxiliary',
    component: () => import('../views/Auxiliary.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
