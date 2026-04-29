<template>
  <div class="app-container">
    <aside class="sidebar">
      <div class="logo">AI Agent</div>
      <nav>
        <button
          v-for="tab in tabs"
          :key="tab.key"
          :class="['nav-btn', { active: currentTab === tab.key }]"
          @click="currentTab = tab.key"
        >
          {{ tab.label }}
        </button>
      </nav>
    </aside>
    <main class="main-content">
      <ChatView />
    </main>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import ChatView from './views/ChatView.vue'

const currentTab = ref('chat')
const tabs = [
  { key: 'chat', label: '💬 对话' },
]
</script>

<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: -apple-system, BlinkMacSystemFont, sans-serif; }

.app-container {
  display: flex;
  height: 100vh;
  background: #f5f5f5;
}

.sidebar {
  width: 200px;
  background: #1a1a2e;
  color: white;
  display: flex;
  flex-direction: column;
  padding: 16px;
}

.logo {
  font-size: 18px;
  font-weight: bold;
  margin-bottom: 24px;
  text-align: center;
}

.nav-btn {
  width: 100%;
  padding: 10px;
  margin-bottom: 8px;
  border: none;
  border-radius: 6px;
  background: transparent;
  color: #aaa;
  cursor: pointer;
  text-align: left;
  font-size: 14px;
}

.nav-btn.active {
  background: #16213e;
  color: white;
}

.main-content {
  flex: 1;
  display: flex;
  flex-direction: column;
}
</style>
