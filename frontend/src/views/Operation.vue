<template>
  <div class="operation-page">
    <h1>🚀 运营操作台</h1>

    <!-- 产品选择 -->
    <div class="product-select">
      <div 
        v-for="product in products" 
        :key="product.id"
        class="product-card"
        :class="{ active: selectedProduct?.id === product.id }"
        @click="selectProduct(product)"
      >
        {{ product.name }}
      </div>
    </div>

    <!-- 产品数据看板 -->
    <div v-if="selectedProduct" class="data-board">
      <h3>{{ selectedProduct.name }}</h3>
      <div class="metrics">
        <div class="metric">
          <span class="value">{{ selectedProduct.dau || 0 }}</span>
          <span class="label">日活(DAU)</span>
        </div>
        <div class="metric">
          <span class="value">{{ selectedProduct.retention || '0%' }}</span>
          <span class="label">次日留存</span>
        </div>
        <div class="metric">
          <span class="value">¥{{ selectedProduct.revenue || 0 }}</span>
          <span class="label">日收入</span>
        </div>
        <div class="metric">
          <span class="value">{{ selectedProduct.conversion || '0%' }}</span>
          <span class="label">转化率</span>
        </div>
      </div>
    </div>

    <!-- 渠道选择 -->
    <div v-if="selectedProduct" class="channel-section">
      <h4>选择推广渠道</h4>
      <div class="channels">
        <div 
          v-for="ch in channels" 
          :key="ch.id"
          class="channel"
          :class="{ active: selectedChannel === ch.id }"
          @click="selectedChannel = ch.id"
        >
          <span class="ch-icon">{{ ch.icon }}</span>
          <span class="ch-name">{{ ch.name }}</span>
          <span class="ch-cost">¥{{ ch.cost }}/次</span>
        </div>
      </div>
    </div>

    <!-- 预算设置 -->
    <div v-if="selectedChannel" class="budget-section">
      <h4>设置投放预算</h4>
      <input 
        type="range" 
        v-model="budget" 
        :min="100" 
        :max="10000" 
        :step="100"
      />
      <div class="budget-value">¥{{ budget }}</div>
    </div>

    <!-- 提交按钮 -->
    <button v-if="selectedChannel" @click="submit" class="submit-btn">
      执行运营操作
    </button>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { productApi } from '../api'

const products = ref<any[]>([])
const selectedProduct = ref<any>(null)
const selectedChannel = ref<any>(null)
const budget = ref(1000)

const channels = [
  { id: 1, name: '微信公众号', icon: '📱', cost: 200 },
  { id: 2, name: '抖音广告', icon: '🎵', cost: 500 },
  { id: 3, name: '小红书', icon: '📕', cost: 300 },
  { id: 4, name: 'B站推广', icon: '📺', cost: 400 },
]

onMounted(async () => {
  try {
    const res = await productApi.all()
    products.value = res.data
    if (products.value.length > 0) {
      selectedProduct.value = products.value[0]
    }
  } catch (e) {
    console.error('获取产品列表失败', e)
  }
})

function selectProduct(product: any) {
  selectedProduct.value = product
  selectedChannel.value = null
}

function submit() {
  alert(`运营操作已提交！\n产品：${selectedProduct.value.name}\n渠道：${channels.find(c => c.id === selectedChannel.value)?.name}\n预算：¥${budget.value}`)
}
</script>

<style scoped>
.operation-page {
  min-height: 100vh;
  padding: 40px 20px;
  background: linear-gradient(135deg, #1a1a2e, #16213e);
}

h1 {
  color: white;
  text-align: center;
  margin-bottom: 24px;
}

h4 {
  color: white;
  margin: 16px 0;
}

.product-select {
  display: flex;
  justify-content: center;
  gap: 12px;
  flex-wrap: wrap;
  margin-bottom: 24px;
}

.product-card {
  padding: 12px 24px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 8px;
  color: white;
  cursor: pointer;
  transition: all 0.2s;
}

.product-card.active {
  background: #4fc3f7;
  color: #1a1a2e;
}

.data-board {
  max-width: 600px;
  margin: 0 auto 24px;
  padding: 20px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  color: white;
}

.metrics {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  margin-top: 16px;
}

.metric {
  text-align: center;
}

.metric .value {
  display: block;
  font-size: 24px;
  font-weight: bold;
  color: #4fc3f7;
}

.metric .label {
  font-size: 12px;
  color: #aaa;
}

.channels {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 12px;
  max-width: 500px;
  margin: 0 auto;
}

.channel {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 8px;
  color: white;
  cursor: pointer;
  transition: all 0.2s;
}

.channel.active {
  background: #4fc3f7;
  color: #1a1a2e;
}

.ch-icon {
  font-size: 20px;
}

.ch-name {
  flex: 1;
}

.ch-cost {
  font-size: 12px;
  opacity: 0.8;
}

.budget-section {
  max-width: 500px;
  margin: 24px auto;
  text-align: center;
}

.budget-section input {
  width: 100%;
}

.budget-value {
  font-size: 32px;
  color: #4fc3f7;
  font-weight: bold;
  margin-top: 12px;
}

.submit-btn {
  display: block;
  width: 200px;
  margin: 24px auto;
  padding: 14px;
  border: none;
  border-radius: 25px;
  background: linear-gradient(135deg, #4fc3f7, #2196f3);
  color: white;
  font-size: 16px;
  cursor: pointer;
}
</style>
