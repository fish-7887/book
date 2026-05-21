<template>
  <div>
    <div class="stats-bar">
      <div class="stat-item">
        <span class="stat-value">{{ bookStore.stats.total }}</span>
        <span class="stat-label">总计</span>
      </div>
      <div class="stat-item">
        <span class="stat-value">{{ bookStore.stats.unread }}</span>
        <span class="stat-label">未读</span>
      </div>
      <div class="stat-item">
        <span class="stat-value">{{ bookStore.stats.reading }}</span>
        <span class="stat-label">阅读中</span>
      </div>
      <div class="stat-item">
        <span class="stat-value">{{ bookStore.stats.completed }}</span>
        <span class="stat-label">已读完</span>
      </div>
    </div>

    <div class="search-bar">
      <input 
        v-model="searchKeyword" 
        type="text" 
        placeholder="🔍 搜索书名或作者..."
        class="search-input"
      />
    </div>

    <div v-if="bookStore.loading" class="loading">加载中...</div>
    
    <div v-else class="book-grid">
      <BookCard
        v-for="book in filteredBooks"
        :key="book.id"
        :book="book"
        @delete="handleDelete"
        @toggle-status="handleToggleStatus"
        @edit="openEditModal"
      />
    </div>

    <div v-if="filteredBooks.length === 0 && !bookStore.loading" class="empty">
      <p>📭 暂无图书，添加一本吧！</p>
    </div>

    <button class="fab" @click="openAddModal">+</button>

    <BookForm
      v-if="showModal"
      :isEdit="isEditMode"
      :initialData="editingBook"
      @submit="handleSubmit"
      @close="showModal = false"
    />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useBookStore } from '../stores/bookStore'
import BookCard from './BookCard.vue'
import BookForm from './BookForm.vue'

const bookStore = useBookStore()
const searchKeyword = ref('')
const showModal = ref(false)
const isEditMode = ref(false)
const editingBook = ref(null)

const filteredBooks = computed(() => {
  if (!searchKeyword.value) return bookStore.books
  const keyword = searchKeyword.value.toLowerCase()
  return bookStore.books.filter(book =>
    book.title.toLowerCase().includes(keyword) ||
    book.author.toLowerCase().includes(keyword)
  )
})

const openAddModal = () => {
  isEditMode.value = false
  editingBook.value = null
  showModal.value = true
}

const openEditModal = (book) => {
  isEditMode.value = true
  editingBook.value = { ...book }
  showModal.value = true
}

const handleSubmit = async (bookData) => {
  let result
  if (isEditMode.value) {
    result = await bookStore.updateBook(editingBook.value.id, bookData)
  } else {
    result = await bookStore.addBook(bookData)
  }
  
  if (result.success) {
    showModal.value = false
  } else {
    alert(result.error)
  }
}

const handleDelete = async (id) => {
  if (confirm('确定要删除这本书吗？')) {
    await bookStore.deleteBook(id)
  }
}

const handleToggleStatus = async (id, currentStatus) => {
  await bookStore.toggleStatus(id, currentStatus)
}

onMounted(() => {
  bookStore.fetchBooks()
  bookStore.fetchStats()
})
</script>

<style scoped>
.stats-bar {
  display: flex;
  gap: 16px;
  margin-bottom: 24px;
}

.stat-item {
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

.search-bar {
  margin-bottom: 24px;
}

.search-input {
  width: 100%;
  padding: 12px;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.book-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 20px;
}

.loading {
  text-align: center;
  padding: 40px;
  color: white;
}

.empty {
  text-align: center;
  padding: 60px;
  background: white;
  border-radius: 16px;
  color: #999;
}

.fab {
  position: fixed;
  bottom: 30px;
  right: 30px;
  width: 56px;
  height: 56px;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  font-size: 28px;
  cursor: pointer;
  box-shadow: 0 4px 12px rgba(0,0,0,0.3);
  transition: transform 0.2s;
}

.fab:hover {
  transform: scale(1.1);
}
</style>