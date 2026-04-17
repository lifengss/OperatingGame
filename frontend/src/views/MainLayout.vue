<template>
  <div class="game-container">
    <!-- 背景图 -->
    <div class="bg-layer">
      <img src="/images/office_bg1.png" class="bg-image" alt="办公室背景" />
    </div>

    <!-- 左上角：角色卡片 -->
    <div class="char-card">
      <div class="avatar">
        <img :src="avatarUrl" alt="角色头像" />
      </div>
      <div class="info">
        <div class="nickname">{{ nickname }}</div>
        <div class="level">{{ level }} · {{ jobTitle }}</div>
        <div class="exp">经验 {{ exp }}/{{ nextExp }}</div>
      </div>
    </div>

    <!-- 右上角：资源栏 -->
    <div class="resource-bar">
      <div class="resource">
        <span class="icon">💰</span>
        <span class="value">{{ coins }}</span>
      </div>
      <div class="resource">
        <span class="icon">⚡</span>
        <span class="value">{{ feedbackPoints }}</span>
      </div>
    </div>

    <!-- 底部导航 -->
    <div class="bottom-nav">
      <router-link to="/map" class="nav-item">
        <span class="icon">🌍</span>
        <span class="label">出门逛逛</span>
      </router-link>
      <router-link to="/tasks" class="nav-item">
        <span class="icon">📋</span>
        <span class="label">任务中心</span>
      </router-link>
      <router-link to="/operation" class="nav-item highlight">
        <span class="icon">🚀</span>
        <span class="label">运营操作</span>
      </router-link>
      <router-link to="/tutorial" class="nav-item">
        <span class="icon">🎓</span>
        <span class="label">新手村</span>
      </router-link>
      <router-link to="/profile" class="nav-item">
        <span class="icon">👤</span>
        <span class="label">个人中心</span>
      </router-link>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '../stores/auth'
import { characterApi } from '../api'
import { useRouter } from 'vue-router'

const auth = useAuthStore()
const router = useRouter()

const nickname = ref('游客')
const level = ref(1)
const exp = ref(0)
const coins = ref(100)
const feedbackPoints = ref(50)
const avatar = ref('female2_head')

const avatarUrl = computed(() => `/images/role/${avatar.value}.png`)

const jobTitle = computed(() => {
  const titles = ['专员', '主管', '经理', '总监', 'VP']
  return titles[Math.min(level.value - 1, 4)]
})

const nextExp = computed(() => level.value * 100)

onMounted(async () => {
  if (auth.token) {
    try {
      const res = await characterApi.me()
      const data = res.data
      nickname.value = data.nickname || '游客'
      level.value = data.job_level || 1
      exp.value = data.job_exp || 0
      coins.value = data.budget || 100
      feedbackPoints.value = data.feedback_points || 50
      avatar.value = data.avatar || 'female2_head'
    } catch (e) {
      console.error('获取角色信息失败', e)
    }
  }
})
</script>

<style scoped>
.game-container {
  position: relative;
  width: 100vw;
  height: 100vh;
  overflow: hidden;
}

.bg-layer {
  position: absolute;
  inset: 0;
  z-index: 0;
}

.bg-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* 角色卡片 */
.char-card {
  position: absolute;
  top: 20px;
  left: 20px;
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  background: rgba(0, 0, 0, 0.6);
  border-radius: 12px;
  backdrop-filter: blur(10px);
  z-index: 10;
}

.avatar img {
  width: 56px;
  height: 56px;
  border-radius: 50%;
  border: 2px solid #4fc3f7;
}

.info {
  color: white;
}

.nickname {
  font-size: 16px;
  font-weight: bold;
}

.level {
  font-size: 12px;
  color: #4fc3f7;
  margin: 4px 0;
}

.exp {
  font-size: 11px;
  color: #aaa;
}

/* 资源栏 */
.resource-bar {
  position: absolute;
  top: 20px;
  right: 20px;
  display: flex;
  gap: 16px;
  padding: 10px 16px;
  background: rgba(0, 0, 0, 0.6);
  border-radius: 20px;
  backdrop-filter: blur(10px);
  z-index: 10;
}

.resource {
  display: flex;
  align-items: center;
  gap: 6px;
  color: white;
  font-size: 14px;
}

.icon {
  font-size: 16px;
}

/* 底部导航 */
.bottom-nav {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  display: flex;
  justify-content: space-around;
  padding: 12px 20px 20px;
  background: linear-gradient(transparent, rgba(0, 0, 0, 0.8));
  z-index: 10;
}

.nav-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  text-decoration: none;
  color: white;
  opacity: 0.8;
  transition: opacity 0.2s;
}

.nav-item:hover,
.nav-item.router-link-active {
  opacity: 1;
}

.nav-item .icon {
  font-size: 24px;
}

.nav-item .label {
  font-size: 11px;
}

.nav-item.highlight {
  background: linear-gradient(135deg, #4fc3f7, #2196f3);
  padding: 8px 16px;
  border-radius: 20px;
  opacity: 1;
}
</style>
