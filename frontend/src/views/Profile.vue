<template>
  <div class="profile-page">
    <h1>👤 个人中心</h1>

    <div class="profile-card">
      <div class="avatar-large">
        <img :src="avatarUrl" alt="头像" />
      </div>
      <div class="info">
        <h2>{{ nickname }}</h2>
        <p class="title">{{ jobTitle }}</p>
      </div>
    </div>

    <div class="stats">
      <div class="stat">
        <span class="value">{{ level }}</span>
        <span class="label">等级</span>
      </div>
      <div class="stat">
        <span class="value">{{ exp }}</span>
        <span class="label">经验</span>
      </div>
      <div class="stat">
        <span class="value">{{ coins }}</span>
        <span class="label">金币</span>
      </div>
      <div class="stat">
        <span class="value">{{ feedbackPoints }}</span>
        <span class="label">反馈点</span>
      </div>
    </div>

    <div class="attributes">
      <h3>属性面板</h3>
      <div class="attr-list">
        <div class="attr">
          <span class="attr-name">💡 洞察力</span>
          <div class="attr-bar">
            <div class="attr-fill" :style="{ width: insight + '%' }"></div>
          </div>
          <span>{{ insight }}</span>
        </div>
        <div class="attr">
          <span class="attr-name">🤝 协调力</span>
          <div class="attr-bar">
            <div class="attr-fill" :style="{ width: coordination + '%' }"></div>
          </div>
          <span>{{ coordination }}</span>
        </div>
        <div class="attr">
          <span class="attr-name">💰 资源管理</span>
          <div class="attr-bar">
            <div class="attr-fill" :style="{ width: resource + '%' }"></div>
          </div>
          <span>{{ resource }}</span>
        </div>
        <div class="attr">
          <span class="attr-name">🧠 决策力</span>
          <div class="attr-bar">
            <div class="attr-fill" :style="{ width: decision + '%' }"></div>
          </div>
          <span>{{ decision }}</span>
        </div>
      </div>
    </div>

    <button @click="logout" class="logout-btn">退出登录</button>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const auth = useAuthStore()

const nickname = ref(auth.character?.nickname || '游客')
const level = ref(auth.character?.job_level || 1)
const exp = ref(auth.character?.job_exp || 0)
const coins = ref(auth.character?.budget || 100)
const feedbackPoints = ref(auth.character?.feedback_points || 50)
const avatar = ref(auth.character?.avatar || 'female2_head')

const insight = ref(30)
const coordination = ref(25)
const resource = ref(20)
const decision = ref(35)

const avatarUrl = computed(() => `/images/role/${avatar.value}.png`)

const jobTitle = computed(() => {
  const titles = ['专员', '主管', '经理', '总监', 'VP']
  return titles[Math.min(level.value - 1, 4)]
})

function logout() {
  auth.logout()
  router.push('/login')
}
</script>

<style scoped>
.profile-page {
  min-height: 100vh;
  padding: 40px 20px;
  background: linear-gradient(135deg, #1a1a2e, #16213e);
}

h1 {
  color: white;
  text-align: center;
  margin-bottom: 24px;
}

.profile-card {
  text-align: center;
  margin-bottom: 24px;
}

.avatar-large img {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  border: 3px solid #4fc3f7;
}

.info h2 {
  color: white;
  margin: 12px 0 4px;
}

.info .title {
  color: #4fc3f7;
}

.stats {
  display: flex;
  justify-content: center;
  gap: 24px;
  margin-bottom: 24px;
}

.stat {
  text-align: center;
}

.stat .value {
  display: block;
  font-size: 24px;
  color: #4fc3f7;
  font-weight: bold;
}

.stat .label {
  font-size: 12px;
  color: #aaa;
}

.attributes {
  max-width: 400px;
  margin: 0 auto 24px;
}

.attributes h3 {
  color: white;
  margin-bottom: 16px;
  text-align: center;
}

.attr-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.attr {
  display: flex;
  align-items: center;
  gap: 12px;
  color: white;
}

.attr-name {
  width: 100px;
  font-size: 13px;
}

.attr-bar {
  flex: 1;
  height: 8px;
  background: rgba(255, 255, 255, 0.2);
  border-radius: 4px;
  overflow: hidden;
}

.attr-fill {
  height: 100%;
  background: linear-gradient(90deg, #4fc3f7, #2196f3);
  transition: width 0.3s;
}

.attr > span:last-child {
  width: 30px;
  text-align: right;
  color: #4fc3f7;
}

.logout-btn {
  display: block;
  width: 200px;
  margin: 0 auto;
  padding: 12px;
  border: none;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.1);
  color: white;
  cursor: pointer;
}

.logout-btn:hover {
  background: rgba(255, 100, 100, 0.3);
}
</style>
