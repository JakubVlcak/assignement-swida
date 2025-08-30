<template>
  <header class="bg-white shadow-md">
    <nav class="container mx-auto px-4 py-4 flex justify-center space-x-4">
      <router-link 
        to="/orders" 
        class="px-4 py-2 rounded-md text-gray-700 hover:bg-gray-100 transition-colors duration-200"
        :class="{ 'bg-gray-100 font-semibold': $route.path === '/orders' }"
      >
        Order List
      </router-link>
      <router-link 
        to="/orders/create" 
        class="px-4 py-2 rounded-md text-gray-700 hover:bg-gray-100 transition-colors duration-200"
        :class="{ 'bg-gray-100 font-semibold': $route.path === '/orders/create' }"
      >
        Create Order
      </router-link>
    </nav>
  </header>
</template>


<style>
@import "tailwindcss";
</style>