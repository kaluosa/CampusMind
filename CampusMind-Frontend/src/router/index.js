import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/login/Login.vue'
import StudentDashboard from '../views/student/index.vue'
import AdminDashboard from '../views/admin/index.vue'

const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', component: Login, meta: { public: true } },
  { path: '/student', component: StudentDashboard, meta: { requiresAuth: true, role: 'student' } },
  { path: '/admin', component: AdminDashboard, meta: { requiresAuth: true, role: 'admin' } },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  if (to.meta.public) {
    return next()
  }
  const token = localStorage.getItem('token')
  const role = localStorage.getItem('role')
  if (!token) {
    return next('/login')
  }
  if (to.meta.role && to.meta.role !== role) {
    return next('/login')
  }
  return next()
})

export default router
