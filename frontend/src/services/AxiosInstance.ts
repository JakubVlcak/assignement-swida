import { API_URL } from '@/const'
import axios from 'axios'

const axiosInstance = axios.create({
  baseURL: API_URL,
  withCredentials: true,
  headers: {
    'Content-Type': 'application/json',
  }
})

export const useAxios = () => {
  return {
    axios: axiosInstance
  }
}

export default axiosInstance