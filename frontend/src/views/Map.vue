<template>
  <div class="map-page">
    <h1>🌍 世界地图</h1>
    <p class="subtitle">选择目的地，开启你的运营之旅</p>

    <div class="map-container">
      <img src="/images/map1.png" alt="游戏地图" class="map-bg" />

      <!-- 地点标记 -->
      <div 
        v-for="location in locations" 
        :key="location.id"
        class="location-marker"
        :style="{ left: location.x + '%', top: location.y + '%' }"
        @click="goTo(location)"
      >
        <div class="marker-icon">{{ location.icon }}</div>
        <div class="marker-label">{{ location.name }}</div>
      </div>
    </div>

    <button @click="goBack" class="back-btn">← 返回办公室</button>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'

const router = useRouter()

const locations = [
  { id: 1, name: '数据中心', icon: '📊', x: 25, y: 35, route: '/tasks' },
  { id: 2, name: '运营中心', icon: '🚀', x: 50, y: 45, route: '/operation' },
  { id: 3, name: '培训学院', icon: '🎓', x: 75, y: 35, route: '/tutorial' },
  { id: 4, name: '休息区', icon: '☕', x: 35, y: 60, route: '/' },
]

function goTo(location: any) {
  router.push(location.route)
}

function goBack() {
  router.push('/')
}
</script>

<style scoped>
.map-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #1a1a2e, #16213e);
  padding-bottom: 40px;
}

h1 {
  color: white;
  text-align: center;
  padding-top: 40px;
  margin-bottom: 8px;
}

.subtitle {
  text-align: center;
  color: #4fc3f7;
  margin-bottom: 24px;
}

.map-container {
  position: relative;
  max-width: 800px;
  margin: 0 auto;
  padding: 0 20px;
}

.map-bg {
  width: 100%;
  border-radius: 12px;
  opacity: 0.8;
}

.location-marker {
  position: absolute;
  transform: translate(-50%, -50%);
  cursor: pointer;
  text-align: center;
  transition: transform 0.2s;
}

.location-marker:hover {
  transform: translate(-50%, -50%) scale(1.1);
}

.marker-icon {
  font-size: 32px;
  margin-bottom: 4px;
}

.marker-label {
  background: rgba(0, 0, 0, 0.7);
  padding: 4px 8px;
  border-radius: 4px;
  color: white;
  font-size: 12px;
  white-space: nowrap;
}

.back-btn {
  display: block;
  width: 200px;
  margin: 24px auto 0;
  padding: 12px;
  border: none;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.1);
  color: white;
  cursor: pointer;
}
</style>
