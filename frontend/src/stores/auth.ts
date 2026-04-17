import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('token') || '')
  const character = ref<any>(null)

  function setToken(t: string) {
    token.value = t
    localStorage.setItem('token', t)
  }

  function setCharacter(c: any) {
    character.value = c
  }

  function logout() {
    token.value = ''
    character.value = null
    localStorage.removeItem('token')
  }

  return { token, character, setToken, setCharacter, logout }
})
