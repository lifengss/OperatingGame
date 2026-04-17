import { createRouter, createWebHistory } from 'vue-router'
import MainLayout from '../views/MainLayout.vue'
import Login from '../views/Login.vue'
import Tutorial from '../views/Tutorial.vue'
import Tasks from '../views/Tasks.vue'
import Operation from '../views/Operation.vue'
import Profile from '../views/Profile.vue'
import Map from '../views/Map.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: MainLayout },
    { path: '/login', component: Login },
    { path: '/tutorial', component: Tutorial },
    { path: '/tasks', component: Tasks },
    { path: '/operation', component: Operation },
    { path: '/profile', component: Profile },
    { path: '/map', component: Map },
  ]
})

export default router
