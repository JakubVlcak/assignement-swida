import { createRouter, createWebHistory } from 'vue-router'
import OrderListView from '@/views/OrderListView.vue'
import CreateOrderView from '@/views/CreateOrderView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/orders',
      name: 'orders',
      component: OrderListView
    },
    {
      path: '/orders/create',
      name: 'create-order',
      component: CreateOrderView
    }
  ]
})

export default router
