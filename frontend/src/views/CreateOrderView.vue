<template>
  <div class="container mx-auto px-4 py-8">
    <h1 class="text-2xl font-bold mb-6">Create New Order</h1>
    
    <!-- Success/Error Messages -->
    <div v-if="message" class="mb-4 p-4 rounded" :class="messageType === 'success' ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'">
      {{ message }}
    </div>
    
    <form @submit.prevent="submitOrder" class="space-y-6">
      <div class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700">Customer Name</label>
          <input v-model="order.customer_name" type="text" required class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500">
        </div>
        
       
        
        <div>
          <label class="block text-sm font-medium text-gray-700">Date</label>
          <input v-model="order.date" type="date" required class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500">
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700">User</label>
          <select v-model="order.user" required class="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500">
            <option value="">Select a user</option>
            <option v-for="user in users" :key="user.user_id" :value="user.user_id">
              {{ user.username }}
            </option>
          </select>
        </div>
      </div>

      <div class="space-y-4">
        <h2 class="text-xl font-semibold">Waypoints</h2>
        <div v-for="(waypoint, index) in order.waypoints" :key="index" class="p-4 border rounded">
          <div class="space-y-4">
            <div>
              <label class="block text-sm font-medium text-gray-700">Location Address</label>
              <input v-model="waypoint.location_address" type="text" required class="mt-1 block w-full rounded-md border-gray-300 shadow-sm">
            </div>
            
            <div>
              <label class="block text-sm font-medium text-gray-700">Type</label>
              <select v-model="waypoint.type" required class="mt-1 block w-full rounded-md border-gray-300 shadow-sm">
                <option value="PICKUP">Pickup</option>
                <option value="DELIVERY">Delivery</option>
              </select>
            </div>
          </div>
          <button @click.prevent="removeWaypoint(index)" class="mt-2 text-red-600 hover:text-red-800">Remove Waypoint</button>
        </div>
        
        <button @click.prevent="addWaypoint" class="px-4 py-2 bg-green-600 text-white rounded hover:bg-green-700">Add Waypoint</button>
      </div>

      <button type="submit" :disabled="isSubmitting" class="w-full px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 disabled:bg-blue-300">
        {{ isSubmitting ? 'Creating Order...' : 'Create Order' }}
      </button>
    </form>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useAxios } from '@/services/AxiosInstance'
import { useRouter } from 'vue-router'

const { axios } = useAxios()
const router = useRouter()

interface Waypoint {
  location_address: string
  type: 'PICKUP' | 'DELIVERY'
}

interface User {
  user_id: string
  username: string
}

interface OrderForm {
  customer_name: string
  date: string
  user: string
  waypoints: Waypoint[]
}

const users = ref<User[]>([])
const order = ref<OrderForm>({
  customer_name: '',
  date: '',
  user: '',
  waypoints: []
})

const isSubmitting = ref(false)
const message = ref('')
const messageType = ref<'success' | 'error'>('success')

const showMessage = (text: string, type: 'success' | 'error') => {
  message.value = text
  messageType.value = type
  setTimeout(() => {
    message.value = ''
  }, 5000)
}

const fetchUsers = async () => {
  try {
    const response = await axios.get('/api/users/')
    users.value = response.data.results || response.data
  } catch (error) {
    console.error('Error fetching users:', error)
    showMessage('Error fetching users', 'error')
  }
}

onMounted(() => {
  fetchUsers()
})

const addWaypoint = () => {
  order.value.waypoints.push({
    location_address: '',
    type: 'PICKUP'
  })
}

const removeWaypoint = (index: number) => {
  order.value.waypoints.splice(index, 1)
}

const submitOrder = async () => {
  if (isSubmitting.value) return
  
  isSubmitting.value = true
  
  try {
    const payload = {
      customer_name: order.value.customer_name,
      date: order.value.date,
      user: order.value.user,
      waypoints: order.value.waypoints.map(waypoint => ({
        location_address: waypoint.location_address,
        type: waypoint.type
      }))
    }
    
    const response = await axios.post('/api/orders/', payload)
    
    showMessage('Order created successfully!', 'success')
    
      // Reset form
    order.value = {
      customer_name: '',
      date: '',
      user: '',
      waypoints: []
    }
    
  } catch (error: any) {
    console.error('Error creating order:', error)
    const errorMessage = error.response?.data?.detail || 
                        error.response?.data?.message || 
                        'Error creating order. Please try again.'
    showMessage(errorMessage, 'error')
  } finally {
    isSubmitting.value = false
  }
}
</script>