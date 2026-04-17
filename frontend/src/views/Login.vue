<template>
  <div class="login-page">
    <div class="login-box">
      <h1>🎮 软件产品运营模拟</h1>
      <p class="subtitle">从运营专员到VP的职场晋升之路</p>

      <div class="form">
        <input v-model="username" placeholder="用户名" />
        <input v-model="password" type="password" placeholder="密码" />
        <button @click="handleLogin">登录</button>
        <button @click="handleRegister" class="secondary">注册</button>
        <button @click="handleGuest" class="guest">游客体验</button>
      </div>

      <p class="error" v-if="error">{{ error }}</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { accountApi, characterApi } from '../api'

const router = useRouter()
const auth = useAuthStore()

const username = ref('')
const password = ref('')
const error = ref('')

async function handleLogin() {
  try {
    const res = await accountApi.login({ username: username.value, password: password.value })
    auth.setToken(res.data.token)
    const charRes = await characterApi.me()
    auth.setCharacter(charRes.data)
    router.push('/')
  } catch (e: any) {
    error.value = e.response?.data?.detail || '登录失败'
  }
}

async function handleRegister() {
  try {
    const nickname = username.value || '玩家' + Math.floor(Math.random() * 1000)
    const res = await accountApi.register({ 
      username: username.value, 
      password: password.value,
      nickname 
    })
    auth.setToken(res.data.token)
    const charRes = await characterApi.me()
    auth.setCharacter(charRes.data)
    router.push('/')
  } catch (e: any) {
    error.value = e.response?.data?.detail || '注册失败'
  }
}

async function handleGuest() {
  try {
    const res = await accountApi.guest()
    auth.setToken(res.data.token)
    const charRes = await characterApi.me()
    auth.setCharacter(charRes.data)
    router.push('/')
  } catch (e: any) {
    error.value = '游客模式暂时不可用'
  }
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #1a1a2e, #16213e);
}

.login-box {
  background: rgba(255, 255, 255, 0.1);
  padding: 40px;
  border-radius: 20px;
  text-align: center;
  backdrop-filter: blur(10px);
  min-width: 320px;
}

h1 {
  color: white;
  margin-bottom: 8px;
}

.subtitle {
  color: #4fc3f7;
  margin-bottom: 30px;
  font-size: 14px;
}

.form {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

input {
  padding: 12px 16px;
  border: none;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.9);
  font-size: 14px;
}

button {
  padding: 12px;
  border: none;
  border-radius: 8px;
  background: linear-gradient(135deg, #4fc3f7, #2196f3);
  color: white;
  font-size: 16px;
  cursor: pointer;
  transition: transform 0.2s;
}

button:hover {
  transform: scale(1.02);
}

button.secondary {
  background: rgba(255, 255, 255, 0.2);
}

button.guest {
  background: transparent;
  border: 1px solid #4fc3f7;
}

.error {
  color: #ff6b6b;
  margin-top: 16px;
  font-size: 14px;
}
</style>
