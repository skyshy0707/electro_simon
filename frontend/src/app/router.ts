import { createRouter, createWebHistory } from 'vue-router'
import ChatPage from '@/pages/ChatPage.vue'
import AuthPage from '@/pages/AuthPage.vue'
import OAuthCallbackPage from '@/pages/OAuthCallbackPage.vue'
import ErrorPage from '@/shared/components/ErrorPage.vue'

const routes = [
  { path: '/', name: 'chat', component: ChatPage },
  { path: '/auth', name: 'auth', component: AuthPage },
  {
    path: '/auth/oauth/:provider/access-token',
    name: 'oauth-callback',
    component: OAuthCallbackPage
  },
  {
    path: '/error/:code',
    name: 'error',
    component: ErrorPage,
    props: true
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'not-found',
    component: ErrorPage,
    props: { code: 404, title: 'Страница не найдена', description: 'Запрашиваемая страница не существует' }
  }
]

export const router = createRouter({
  history: createWebHistory(),
  routes
})

// Auth guard: защищаем чат от неавторизованного доступа
router.beforeEach((to, from, next) => {
  const isAuthenticated = !!localStorage.getItem('token')
  const publicRoutes = ['auth', 'oauth-callback', 'error', 'not-found']

  if (!isAuthenticated && !publicRoutes.includes(to.name as string)) {
    next({ name: 'auth' })
  } else {
    next()
  }
})