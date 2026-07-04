import { defineStore } from 'pinia'

export const useUserStore = defineStore('user', {
  state: () => ({
    token: localStorage.getItem('token') || '',
    role: localStorage.getItem('role') || '',
    username: localStorage.getItem('username') || '',
    full_name: localStorage.getItem('full_name') || '',
    is_default_password: false,
  }),
  actions: {
    setUser(user) {
      this.token = user.token
      this.role = user.role
      this.username = user.username
      this.full_name = user.full_name
      this.is_default_password = user.is_default_password
      localStorage.setItem('token', user.token)
      localStorage.setItem('role', user.role)
      localStorage.setItem('username', user.username)
      localStorage.setItem('full_name', user.full_name)
    },
    logout() {
      this.token = ''
      this.role = ''
      this.username = ''
      this.full_name = ''
      this.is_default_password = false
      localStorage.clear()
    },
  },
})
