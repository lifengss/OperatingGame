<template>
  <div class="tutorial-page">
    <h1>🎓 新手村</h1>
    <p class="desc">完成以下4个任务，学习游戏基本操作</p>

    <div class="task-list">
      <div 
        v-for="task in tasks" 
        :key="task.id"
        class="task-card"
        :class="{ completed: task.completed }"
      >
        <div class="task-header">
          <span class="task-id">{{ task.id }}</span>
          <span class="task-title">{{ task.title }}</span>
          <span class="task-status">{{ task.completed ? '✅' : '🔒' }}</span>
        </div>
        <p class="task-desc">{{ task.description }}</p>
        <div class="task-reward">
          <span>💰 +{{ task.coins }}</span>
          <span>⭐ +{{ task.exp }}经验</span>
        </div>
        <button 
          v-if="!task.completed" 
          @click="startTask(task)"
          :disabled="!task.unlocked"
        >
          {{ task.unlocked ? '开始任务' : '前置任务未完成' }}
        </button>
      </div>
    </div>

    <button v-if="allCompleted" @click="goToMain" class="finish-btn">
      🎉 进入正式游戏
    </button>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { taskApi } from '../api'

const router = useRouter()

const tasks = ref([
  { id: 1, title: '编写第一条推广文案', description: '为KOS产品撰写一条产品介绍文案，发布到微信公众号', coins: 50, exp: 20, completed: false, unlocked: true },
  { id: 2, title: '制定首次广告投放预算', description: '分析产品数据，制定1000元的广告投放预算方案', coins: 80, exp: 30, completed: false, unlocked: false },
  { id: 3, title: '分析竞品制定策略', description: '分析竞品数据，制定差异化运营策略', coins: 100, exp: 40, completed: false, unlocked: false },
  { id: 4, title: '完成首次运营决策', description: '综合分析数据，做出一次关键运营决策', coins: 120, exp: 50, completed: false, unlocked: false },
])

const allCompleted = computed(() => tasks.value.every(t => t.completed))

onMounted(async () => {
  try {
    const res = await taskApi.tutorial()
    // 更新任务状态
    const data = res.data
    if (data.tasks) {
      data.tasks.forEach((t: any) => {
        const task = tasks.value.find(x => x.id === t.id)
        if (task) {
          task.completed = t.completed
        }
      })
      // 更新解锁状态
      for (let i = 1; i < tasks.value.length; i++) {
        tasks.value[i].unlocked = tasks.value[i-1].completed
      }
    }
  } catch (e) {
    console.error('获取任务失败', e)
  }
})

function startTask(task: any) {
  router.push('/operation')
}

function goToMain() {
  router.push('/')
}
</script>

<style scoped>
.tutorial-page {
  min-height: 100vh;
  padding: 40px 20px;
  background: linear-gradient(135deg, #1a1a2e, #16213e);
  text-align: center;
}

h1 {
  color: white;
  margin-bottom: 8px;
}

.desc {
  color: #4fc3f7;
  margin-bottom: 30px;
}

.task-list {
  max-width: 600px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.task-card {
  background: rgba(255, 255, 255, 0.1);
  padding: 20px;
  border-radius: 12px;
  text-align: left;
  color: white;
  transition: transform 0.2s;
}

.task-card:hover {
  transform: translateX(8px);
}

.task-card.completed {
  opacity: 0.6;
  border-left: 4px solid #4caf50;
}

.task-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 8px;
}

.task-id {
  background: #4fc3f7;
  color: #1a1a2e;
  padding: 2px 8px;
  border-radius: 4px;
  font-weight: bold;
  font-size: 12px;
}

.task-title {
  flex: 1;
  font-weight: bold;
}

.task-desc {
  font-size: 13px;
  color: #aaa;
  margin: 8px 0;
}

.task-reward {
  display: flex;
  gap: 16px;
  font-size: 13px;
  color: #ffb74d;
  margin: 12px 0;
}

button {
  width: 100%;
  padding: 10px;
  border: none;
  border-radius: 8px;
  background: linear-gradient(135deg, #4fc3f7, #2196f3);
  color: white;
  cursor: pointer;
}

button:disabled {
  background: #555;
  cursor: not-allowed;
}

.finish-btn {
  margin-top: 30px;
  padding: 16px 40px;
  background: linear-gradient(135deg, #4caf50, #2e7d32);
}
</style>
