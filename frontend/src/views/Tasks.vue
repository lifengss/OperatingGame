<template>
  <div class="tasks-page">
    <h1>📋 任务中心</h1>

    <div class="tabs">
      <button 
        :class="{ active: tab === 'daily' }" 
        @click="tab = 'daily'"
      >日常任务</button>
      <button 
        :class="{ active: tab === 'achievement' }" 
        @click="tab = 'achievement'"
      >成就</button>
    </div>

    <div class="task-list">
      <div v-for="task in filteredTasks" :key="task.id" class="task-item">
        <div class="task-info">
          <div class="task-name">{{ task.name }}</div>
          <div class="task-product">{{ task.product_name }}</div>
        </div>
        <div class="task-reward">+{{ task.reward }}</div>
      </div>
    </div>

    <div v-if="filteredTasks.length === 0" class="empty">
      暂无任务
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { taskApi } from '../api'

const tab = ref('daily')

const tasks = ref([
  { id: 1, name: '每日打卡', product_name: '-', reward: '10金币', type: 'daily' },
  { id: 2, name: '完成1次运营操作', product_name: '-', reward: '20金币', type: 'daily' },
])

const filteredTasks = computed(() => tasks.value.filter(t => t.type === tab.value))
</script>

<style scoped>
.tasks-page {
  min-height: 100vh;
  padding: 40px 20px;
  background: linear-gradient(135deg, #1a1a2e, #16213e);
}

h1 {
  color: white;
  text-align: center;
  margin-bottom: 20px;
}

.tabs {
  display: flex;
  justify-content: center;
  gap: 16px;
  margin-bottom: 24px;
}

.tabs button {
  padding: 8px 24px;
  border: none;
  border-radius: 20px;
  background: rgba(255, 255, 255, 0.1);
  color: white;
  cursor: pointer;
}

.tabs button.active {
  background: #4fc3f7;
  color: #1a1a2e;
}

.task-list {
  max-width: 500px;
  margin: 0 auto;
}

.task-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  margin-bottom: 12px;
  color: white;
}

.task-name {
  font-weight: bold;
}

.task-product {
  font-size: 12px;
  color: #4fc3f7;
  margin-top: 4px;
}

.task-reward {
  color: #ffb74d;
}

.empty {
  text-align: center;
  color: #666;
  padding: 40px;
}
</style>
