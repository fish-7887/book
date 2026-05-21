<template>
  <div class="book-card" :class="book.status">
    <div class="book-header">
      <h3>{{ book.title }}</h3>
      <button class="delete-btn" @click="$emit('delete', book.id)" title="删除">🗑️</button>
    </div>
    <p class="author">✍️ {{ book.author }}</p>
    
    <div class="status-section">
      <span class="status-badge" :class="book.status">
        {{ book.status_text }}
      </span>
      <div class="rating" v-if="book.rating > 0">
        {{ '⭐'.repeat(book.rating) }}
      </div>
    </div>

    <div class="actions">
      <button @click="$emit('toggle-status', book.id, book.status)" class="status-btn">
        {{ getNextStatusText }}
      </button>
      <button @click="$emit('edit', book)" class="edit-btn">📝 编辑</button>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps(['book'])
const emit = defineEmits(['delete', 'toggle-status', 'edit'])

const getNextStatusText = computed(() => {
  const map = { 'unread': '开始阅读', 'reading': '标记完成', 'completed': '重读' }
  return map[props.book.status] || '更新状态'
})
</script>

<style scoped>
.book-card {
  background: white;
  border-radius: 12px;
  padding: 16px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  transition: transform 0.2s;
}

.book-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 16px rgba(0,0,0,0.15);
}

.book-card.unread { border-left: 4px solid #ff6b6b; }
.book-card.reading { border-left: 4px solid #ff9f43; }
.book-card.completed { border-left: 4px solid #51cf66; }

.book-header {
  display: flex;
  justify-content: space-between;
  align-items: start;
}

.book-header h3 { font-size: 18px; color: #333; margin-bottom: 8px; }

.author { color: #666; font-size: 14px; margin-bottom: 12px; }

.status-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.status-badge {
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 12px;
}
.status-badge.unread { background: #ffe0e0; color: #c92a2a; }
.status-badge.reading { background: #ffe8cc; color: #e8590c; }
.status-badge.completed { background: #d3f9d8; color: #2b8a3e; }

.rating { font-size: 12px; }

.actions {
  display: flex;
  gap: 8px;
}

.status-btn, .edit-btn {
  flex: 1;
  padding: 6px 12px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 12px;
  transition: all 0.2s;
}

.status-btn {
  background: #f1f3f5;
  color: #495057;
}
.status-btn:hover { background: #e9ecef; }

.edit-btn {
  background: #667eea;
  color: white;
}
.edit-btn:hover { background: #5a67d8; }

.delete-btn {
  background: none;
  border: none;
  cursor: pointer;
  font-size: 18px;
  opacity: 0.5;
}
.delete-btn:hover { opacity: 1; }
</style>