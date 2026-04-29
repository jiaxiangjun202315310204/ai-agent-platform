<template>
  <div class="chat-container">
    <header class="chat-header">
      <span>AI Agent 智能问答</span>
    </header>

    <div class="messages" ref="messagesRef">
      <div v-if="messages.length === 0" class="empty-state">
        <p>请输入你的问题开始对话</p>
      </div>
      <div v-for="(msg, i) in messages" :key="i" :class="['message', msg.role]">
        <div class="bubble">{{ msg.content }}</div>
      </div>
    </div>

    <div class="input-area">
      <input
        v-model="input"
        placeholder="输入消息..."
        @keydown.enter="sendMessage"
        :disabled="loading"
      />
      <button @click="sendMessage" :disabled="loading || !input.trim()">
        {{ loading ? '...' : '发送' }}
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const messages = ref([])
const input = ref('')
const loading = ref(false)
const messagesRef = ref(null)

async function sendMessage() {
  if (!input.value.trim() || loading.value) return
  const text = input.value
  messages.value.push({ role: 'user', content: text })
  input.value = ''
  loading.value = true

  try {
    const res = await fetch('/api/health')
    const data = await res.json()
    messages.value.push({ role: 'assistant', content: JSON.stringify(data) })
  } catch (e) {
    messages.value.push({ role: 'assistant', content: `连接失败: ${e.message}` })
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.chat-container {
  display: flex;
  flex-direction: column;
  height: 100%;
}

.chat-header {
  padding: 16px 24px;
  background: white;
  border-bottom: 1px solid #e0e0e0;
  font-weight: 600;
}

.messages {
  flex: 1;
  overflow-y: auto;
  padding: 24px;
}

.empty-state {
  text-align: center;
  color: #999;
  margin-top: 120px;
}

.message { margin-bottom: 16px; }
.message.user { text-align: right; }
.message.assistant { text-align: left; }

.bubble {
  display: inline-block;
  padding: 10px 16px;
  border-radius: 12px;
  max-width: 70%;
  background: white;
}

.message.user .bubble {
  background: #1a73e8;
  color: white;
}

.message.assistant .bubble {
  background: #e8e8e8;
}

.input-area {
  display: flex;
  padding: 16px 24px;
  background: white;
  border-top: 1px solid #e0e0e0;
  gap: 8px;
}

.input-area input {
  flex: 1;
  padding: 10px 16px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 14px;
  outline: none;
}

.input-area button {
  padding: 10px 20px;
  background: #1a73e8;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}

.input-area button:disabled {
  background: #ccc;
}
</style>
