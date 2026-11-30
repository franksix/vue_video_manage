import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      redirect: '/login'
    },
    {
      path: '/login',
      name: 'Login',
      component: () => import('../views/login.vue')
    },
    {
      path: '/register',
      name: 'Register',
      component: () => import('../views/register.vue')
    },
    {
      path: '/main',
      name: 'Main',
      component: () => import('../views/mainIndex.vue'),
      redirect: 'self/info'
    },
    {
      path: '/self',
      name: 'Self',
      component: () => import('../views/mainIndex.vue'),
      redirect: 'self/info',
      children: [
        {
          path: 'info',
          name: 'SelfInfo',
          component: () => import('../views/self/selfInfo.vue'),
        },
        {
          path: 'pwd',
          name: 'Editpwd',
          component: () => import('../views/self/editPwd.vue'),
        },
      ]
    },
    {
      path: '/stat',
      name: '/Stat',
      component: () => import('../views/mainIndex.vue'),
      redirect: '/stat/play',
      children: [
        {
          path: 'play',
          name: 'PlayData',
          component: () => import('../views/stat/playData.vue'),
        },
        {
          path: 'zan',
          name: 'zanData',
          component: () => import('../views/stat/zanData.vue'),
        },
        // 👇 新增的分区分析路由
        {
          path: 'area',
          name: 'AreaData',
          component: () => import('../views/stat/areaData.vue'),
        },
      ]
    },
    {
      path: '/video',
      name: 'Video',
      component: () => import('../views/mainIndex.vue'),
      redirect: '/video/manage',
      children: [
        {
          path: 'manage',
          name: 'VideoManage',
          component: () => import('../views/videoManage.vue')
        },
        {
          path: '/video/edit',
          name: 'VideoEdit',
          component: () => import('../views/videoEdit.vue')
        }
      ]
    }
  ]
})

export default router