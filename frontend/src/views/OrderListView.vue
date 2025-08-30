<template>
  <div class="container mx-auto px-4 py-8">
    <h1 class="text-2xl font-bold mb-6">Orders List</h1>
    
    <!-- Filters -->
    <div class="mb-6 flex gap-4 items-end">
      <div>
        <label class="block text-sm font-medium text-gray-700 mb-1">Customer Name</label>
        <input
          type="text"
          v-model="filters.customerName"
          placeholder="Search by customer name..."
          class="rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 min-w-[200px]"
          @input="handleCustomerNameChange"
        >
      </div>
      <div>
        <label class="block text-sm font-medium text-gray-700 mb-1">Date From</label>
        <input
          type="date"
          v-model="filters.dateFrom"
          class="rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500"
          @change="fetchOrders"
        >
      </div>
      <div>
        <label class="block text-sm font-medium text-gray-700 mb-1">Date To</label>
        <input
          type="date"
          v-model="filters.dateTo"
          class="rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500"
          @change="fetchOrders"
        >
      </div>
      <button
        @click="clearFilters"
        class="px-4 py-2 text-sm bg-gray-100 text-gray-600 rounded-md hover:bg-gray-200"
      >
        Clear Filters
      </button>
    </div>
    
    <div v-if="loading" class="text-center">
      Loading orders...
    </div>
    
    <div v-else-if="error" class="text-red-500">
      {{ error }}
    </div>
    
    <div v-else class="bg-white shadow-md rounded-lg overflow-hidden">
      <table class="min-w-full divide-y divide-gray-200">
        <thead class="bg-gray-50">
          <tr>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Order Number</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Customer Name</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Date</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">User</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Waypoints</th>
          </tr>
        </thead>
        <tbody class="bg-white divide-y divide-gray-200">
          <tr v-for="order in orders" :key="order.id" class="hover:bg-gray-50">
            <td class="px-6 py-4 whitespace-nowrap">{{ order.order_number }}</td>
            <td class="px-6 py-4 whitespace-nowrap">{{ order.customer_name }}</td>
            <td class="px-6 py-4 whitespace-nowrap">{{ order.date }}</td>
            <td class="px-6 py-4 whitespace-nowrap">{{ order.user }}</td>
            <td class="px-6 py-4 whitespace-nowrap">{{ order.waypoints?.length || 0 }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useAxios } from '@/services/AxiosInstance'

interface Order {
  id: number
  order_number: string
  customer_name: string
  date: string
  user: string
  waypoints?: Array<{
    id: number
    location_address: string
    type: string
  }>
}

const { axios } = useAxios()
const orders = ref<Order[]>([])
const loading = ref(true)
const error = ref<string | null>(null)

interface Filters {
  dateFrom: string
  dateTo: string
  customerName: string
}

const filters = ref<Filters>({
  dateFrom: '',
  dateTo: '',
  customerName: ''
})

// Debounce function to prevent too many API calls
const debounce = (fn: Function, delay: number) => {
  let timeoutId: number
  return function (...args: any[]) {
    clearTimeout(timeoutId)
    timeoutId = window.setTimeout(() => fn.apply(null, args), delay)
  }
}

const handleCustomerNameChange = debounce(() => {
  fetchOrders()
}, 300) // 300ms debounce

const clearFilters = () => {
  filters.value = {
    dateFrom: '',
    dateTo: '',
    customerName: ''
  }
  fetchOrders()
}

const fetchOrders = async () => {
  try {
    loading.value = true
    const params = new URLSearchParams()
    
    if (filters.value.dateFrom) {
      params.append('date_from', filters.value.dateFrom)
    }
    if (filters.value.dateTo) {
      params.append('date_to', filters.value.dateTo)
    }
    if (filters.value.customerName) {
      params.append('customer_name', filters.value.customerName)
    }
    
    const response = await axios.get(`/api/orders/?${params.toString()}`)
    orders.value = response.data.results || response.data
  } catch (err) {
    error.value = 'Failed to load orders'
    console.error('Error fetching orders:', err)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchOrders()
})
</script>