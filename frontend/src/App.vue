<template>
  <div class="app">
    <h1>📚 个人图书管理助手</h1>
    
    <!-- 图书表单（添加 + 编辑弹窗） -->
    <BookForm ref="bookFormRef" />
    
    <!-- 统计卡片 -->
    <div class="stats-bar" v-if="bookStore.stats.total > 0">
      <div class="stat-card">
        <span class="stat-value">{{ bookStore.stats.total }}</span>
        <span class="stat-label">总计</span>
      </div>
      <div class="stat-card">
        <span class="stat-value">{{ bookStore.stats.unread }}</span>
        <span class="stat-label">未读</span>
      </div>
      <div class="stat-card">
        <span class="stat-value">{{ bookStore.stats.reading }}</span>
        <span class="stat-label">阅读中</span>
      </div>
      <div class="stat-card">
        <span class="stat-value">{{ bookStore.stats.completed }}</span>
        <span class="stat-label">已读完</span>
      </div>
    </div>

    <!-- 搜索框 -->
    <div class="search-bar">
      <input 
        v-model="searchKeyword" 
        type="text" 
        placeholder="🔍 搜索书名或作者..."
      />
    </div>

    <!-- 加载状态 -->
    <div v-if="bookStore.loading" class="loading">加载中...</div>
    
    <!-- 图书列表 -->
    <div v-else class="book-list">
      <div v-for="book in filteredBooks" :key="book.id" class="book-card">
        <div class="book-header">
          <h3>{{ book.title }}</h3>
          <div class="book-actions">
            <button @click="openEditModal(book)" class="edit-btn">✏️ 编辑</button>
            <button @click="deleteBook(book.id)" class="delete-btn">🗑️ 删除</button>
          </div>
        </div>
        <p class="author">✍️ {{ book.author }}</p>
        <div class="book-footer">
          <span class="status-badge" :class="book.status">
            {{ book.status_text }}
          </span>
          <span v-if="book.rating > 0" class="rating">
            {{ '⭐'.repeat(book.rating) }}
          </span>
        </div>
      </div>
    </div>

    <!-- 空状态 -->
    <div v-if="filteredBooks.length === 0 && !bookStore.loading" class="empty">
      <p>📭 暂无图书，添加一本吧！</p>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useBookStore } from './stores/bookStore'
import BookForm from './components/BookForm.vue'

const bookStore = useBookStore()
const bookFormRef = ref(null)
const searchKeyword = ref('')

const filteredBooks = computed(() => {
  if (!searchKeyword.value) return bookStore.books
  const keyword = searchKeyword.value.toLowerCase()
  return bookStore.books.filter(book =>
    book.title.toLowerCase().includes(keyword) ||
    book.author.toLowerCase().includes(keyword)
  )
})

const openEditModal = (book) => {
  bookFormRef.value?.openEditModal(book)
}

const deleteBook = async (id) => {
  if (confirm('确定要删除这本书吗？')) {
    await bookStore.deleteBook(id)
  }
}

onMounted(() => {
  bookStore.fetchBooks()
  bookStore.fetchStats()
})
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  padding: 20px;
}

.app {
  max-width: 900px;
  margin: 0 auto;
}

h1 {
  text-align: center;
  color: white;
  margin-bottom: 30px;
}

/* 统计卡片 */
.stats-bar {
  display: flex;
  gap: 16px;
  margin-bottom: 20px;
}

.stat-card {
  flex: 1;
  background: white;
  padding: 16px;
  border-radius: 12px;
  text-align: center;
}

.stat-value {
  display: block;
  font-size: 28px;
  font-weight: bold;
  color: #667eea;
}

.stat-label {
  font-size: 12px;
  color: #666;
}

/* 搜索框 */
.search-bar {
  margin-bottom: 20px;
}

.search-bar input {
  width: 100%;
  padding: 12px;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

/* 图书列表 */
.book-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.book-card {
  background: white;
  padding: 16px;
  border-radius: 12px;
  transition: transform 0.2s;
}

.book-card:hover {
  transform: translateX(4px);
}

.book-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.book-header h3 {
  font-size: 18px;
  color: #333;
}

.book-actions {
  display: flex;
  gap: 8px;
}

.edit-btn, .delete-btn {
  padding: 4px 10px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 12px;
}

.edit-btn {
  background: #667eea;
  color: white;
}

.delete-btn {
  background: #ff6b6b;
  color: white;
}

.author {
  color: #666;
  font-size: 14px;
  margin-bottom: 12px;
}

.book-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.status-badge {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
}

.status-badge.unread { background: #ffe0e0; color: #c92a2a; }
.status-badge.reading { background: #ffe8cc; color: #e8590c; }
.status-badge.completed { background: #d3f9d8; color: #2b8a3e; }

.rating {
  font-size: 12px;
  color: #f59f00;
}

.loading, .empty {
  text-align: center;
  padding: 40px;
  background: white;
  border-radius: 12px;
  color: #666;
}
</style>