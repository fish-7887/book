<template>
  <div class="book-form-container">
    <!-- 添加表单区域（常驻显示） -->
    <div class="book-form add-form">
      <h3>📖 添加新书</h3>
      <form @submit.prevent="handleAdd">
        <div class="form-row">
          <div class="form-group">
            <input 
              v-model="newBook.title" 
              type="text" 
              placeholder="书名 *" 
              required
            />
          </div>
          
          <div class="form-group">
            <input 
              v-model="newBook.author" 
              type="text" 
              placeholder="作者 *" 
              required
            />
          </div>
          
          <div class="form-group small">
            <select v-model="newBook.status">
              <option value="unread">📖 未读</option>
              <option value="reading">🔄 阅读中</option>
              <option value="completed">✅ 已读完</option>
            </select>
          </div>
          
          <div class="form-group rating-group">
            <div class="rating">
              <span 
                v-for="i in 5" 
                :key="i" 
                class="star" 
                :class="{ active: newBook.rating >= i }"
                @click="newBook.rating = i"
              >
                ⭐
              </span>
            </div>
          </div>
          
          <button type="submit" class="add-btn" :disabled="adding">
            {{ adding ? '添加中...' : '➕ 添加' }}
          </button>
        </div>
      </form>
    </div>

    <!-- 编辑弹窗（点击编辑时弹出） -->
    <div v-if="showEditModal" class="modal" @click.self="closeEditModal">
      <div class="modal-content">
        <h2>📝 编辑图书</h2>
        
        <form @submit.prevent="handleEdit">
          <div class="form-group">
            <label>书名 *</label>
            <input v-model="editForm.title" type="text" required />
          </div>
          
          <div class="form-group">
            <label>作者 *</label>
            <input v-model="editForm.author" type="text" required />
          </div>
          
          <div class="form-group">
            <label>阅读状态</label>
            <select v-model="editForm.status">
              <option value="unread">未读</option>
              <option value="reading">阅读中</option>
              <option value="completed">已读完</option>
            </select>
          </div>
          
          <div class="form-group">
            <label>评分</label>
            <div class="rating-select">
              <span 
                v-for="i in 5" 
                :key="i" 
                @click="editForm.rating = i" 
                class="star" 
                :class="{ active: editForm.rating >= i }"
              >
                ⭐
              </span>
            </div>
          </div>
          
          <div class="form-group">
            <label>笔记</label>
            <textarea v-model="editForm.notes" rows="3" placeholder="写下你的读书笔记..."></textarea>
          </div>
          
          <div class="form-actions">
            <button type="button" @click="closeEditModal" class="cancel-btn">取消</button>
            <button type="submit" class="submit-btn" :disabled="editing">
              {{ editing ? '保存中...' : '保存修改' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useBookStore } from '../stores/bookStore'

const bookStore = useBookStore()
const adding = ref(false)
const editing = ref(false)

// 添加表单数据
const newBook = reactive({
  title: '',
  author: '',
  status: 'unread',
  rating: 0
})

// 编辑弹窗相关
const showEditModal = ref(false)
const editForm = reactive({
  id: null,
  title: '',
  author: '',
  status: 'unread',
  rating: 0,
  notes: ''
})

// 添加图书
const handleAdd = async () => {
  if (!newBook.title || !newBook.author) {
    alert('请填写书名和作者')
    return
  }
  
  adding.value = true
  const result = await bookStore.addBook({ ...newBook })
  adding.value = false
  
  if (result.success) {
    // 清空表单
    newBook.title = ''
    newBook.author = ''
    newBook.status = 'unread'
    newBook.rating = 0
  } else {
    alert('添加失败：' + result.error)
  }
}

// 打开编辑弹窗（供父组件调用）
const openEditModal = (book) => {
  editForm.id = book.id
  editForm.title = book.title
  editForm.author = book.author
  editForm.status = book.status
  editForm.rating = book.rating || 0
  editForm.notes = book.notes || ''
  showEditModal.value = true
}

// 提交编辑
const handleEdit = async () => {
  editing.value = true
  const { id, title, author, status, rating, notes } = editForm
  const result = await bookStore.updateBook(id, { title, author, status, rating, notes })
  editing.value = false
  
  if (result.success) {
    closeEditModal()
  } else {
    alert('更新失败：' + result.error)
  }
}

// 关闭编辑弹窗
const closeEditModal = () => {
  showEditModal.value = false
  editForm.id = null
  editForm.title = ''
  editForm.author = ''
  editForm.status = 'unread'
  editForm.rating = 0
  editForm.notes = ''
}

// 暴露方法给父组件
defineExpose({
  openEditModal
})
</script>

<style scoped>
.book-form-container {
  margin-bottom: 20px;
}

/* 添加表单样式 */
.add-form {
  background: white;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.add-form h3 {
  margin-bottom: 15px;
  color: #333;
}

.form-row {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  gap: 12px;
}

.form-group {
  flex: 2;
}

.form-group.small {
  flex: 1;
}

.form-group.rating-group {
  flex: 1;
}

.form-group input, .form-group select {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 14px;
}

.rating {
  display: flex;
  gap: 4px;
  align-items: center;
  height: 40px;
}

.star {
  cursor: pointer;
  opacity: 0.3;
  font-size: 18px;
  transition: opacity 0.2s;
}

.star.active {
  opacity: 1;
}

.add-btn {
  padding: 10px 24px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  white-space: nowrap;
}

.add-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

/* 弹窗样式 */
.modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  border-radius: 16px;
  padding: 24px;
  width: 500px;
  max-width: 90%;
}

.modal-content h2 {
  margin-bottom: 20px;
  color: #333;
}

.form-group {
  margin-bottom: 16px;
}

.form-group label {
  display: block;
  margin-bottom: 6px;
  font-weight: 500;
  color: #555;
}

.form-group textarea {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 8px;
  font-size: 14px;
  resize: vertical;
}

.rating-select {
  display: flex;
  gap: 8px;
  cursor: pointer;
}

.rating-select .star {
  font-size: 24px;
}

.form-actions {
  display: flex;
  gap: 12px;
  margin-top: 20px;
}

.cancel-btn, .submit-btn {
  flex: 1;
  padding: 10px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 14px;
}

.cancel-btn {
  background: #f1f3f5;
  color: #495057;
}

.submit-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.submit-btn:disabled {
  opacity: 0.6;
}
</style>