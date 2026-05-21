import { defineStore } from 'pinia'
import axios from 'axios'

export const useBookStore = defineStore('book', {
  state: () => ({
    books: [],
    stats: { total: 0, unread: 0, reading: 0, completed: 0 },
    loading: false,
    searchKeyword: ''
  }),

  getters: {
    filteredBooks: (state) => {
      if (!state.searchKeyword) return state.books
      const keyword = state.searchKeyword.toLowerCase()
      return state.books.filter(book => 
        book.title.toLowerCase().includes(keyword) ||
        book.author.toLowerCase().includes(keyword)
      )
    }
  },

  actions: {
    async fetchBooks() {
      this.loading = true
      try {
        const res = await axios.get('/api/books')
        this.books = res.data
      } catch (error) {
        console.error('获取图书失败:', error)
      } finally {
        this.loading = false
      }
    },

    async fetchStats() {
      try {
        const res = await axios.get('/api/books/stats/count')
        this.stats = res.data
      } catch (error) {
        console.error('获取统计失败:', error)
      }
    },

    async addBook(bookData) {
      try {
        const res = await axios.post('/api/books', bookData)
        this.books.unshift(res.data)
        this.fetchStats()
        return { success: true }
      } catch (error) {
        return { success: false, error: error.response?.data?.error || '添加失败' }
      }
    },

    async updateBook(id, bookData) {
      try {
        const res = await axios.put(`/api/books/${id}`, bookData)
        const index = this.books.findIndex(b => b.id === id)
        if (index !== -1) this.books[index] = res.data
        this.fetchStats()
        return { success: true }
      } catch (error) {
        return { success: false, error: error.response?.data?.error || '更新失败' }
      }
    },

    async deleteBook(id) {
      try {
        await axios.delete(`/api/books/${id}`)
        this.books = this.books.filter(b => b.id !== id)
        this.fetchStats()
        return { success: true }
      } catch (error) {
        return { success: false, error: '删除失败' }
      }
    },

    async toggleStatus(id, currentStatus) {
      const statusMap = { 'unread': 'reading', 'reading': 'completed', 'completed': 'unread' }
      const newStatus = statusMap[currentStatus]
      return this.updateBook(id, { status: newStatus })
    }
  }
})