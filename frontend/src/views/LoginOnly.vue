<template>
  <div class="auth-container">
    <div class="glass-card auth-card">
      <h2 class="auth-title">欢迎回来</h2>
      <p class="auth-subtitle">请登录以继续使用多模态文本风格转换系统</p>
      
      <el-form :model="loginForm" class="auth-form" @keyup.enter="handleLogin">
        <el-form-item>
          <el-input v-model="loginForm.username" placeholder="用户名" :prefix-icon="User" size="large" />
        </el-form-item>
        <el-form-item>
          <el-input v-model="loginForm.password" type="password" placeholder="密码" show-password :prefix-icon="Lock" size="large" />
        </el-form-item>
        <el-button type="primary" size="large" class="w-full auth-btn" @click="handleLogin" :loading="loading">
          登 录
        </el-button>
      </el-form>
      
      <div class="auth-switch">
        还没有账号？ <router-link to="/register">立即注册</router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { User, Lock } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import axios from 'axios'

const router = useRouter()
const loading = ref(false)

const loginForm = reactive({ username: '', password: '' })

const handleLogin = async () => {
  if (!loginForm.username || !loginForm.password) {
    ElMessage.warning('请输入用户名和密码')
    return
  }
  loading.value = true
  try {
    const res = await axios.post('http://127.0.0.1:8000/api/auth/login/', loginForm)
    localStorage.setItem('user', JSON.stringify(res.data.user))
    ElMessage.success('登录成功')
    router.push('/transfer')
  } catch (error) {
    ElMessage.error(error.response?.data?.error || '登录失败，请检查账号密码')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: calc(100vh - 120px);
}

.auth-card {
  width: 420px;
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(20px);
  border-radius: var(--radius-lg);
  box-shadow: 0 15px 35px rgba(0,0,0,0.1);
  border: 1px solid rgba(255,255,255,0.8);
  padding: 40px;
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
}

.auth-title {
  text-align: center;
  margin: 0 0 10px 0;
  font-size: 28px;
  color: var(--primary-color);
}

.auth-subtitle {
  text-align: center;
  color: #909399;
  margin-bottom: 30px;
  font-size: 14px;
}

.auth-form {
  flex: 1;
}

.w-full {
  width: 100%;
}

.auth-btn {
  margin-top: 10px;
  font-size: 16px;
  letter-spacing: 4px;
  border-radius: 8px;
}

.auth-switch {
  text-align: center;
  margin-top: 20px;
  font-size: 14px;
  color: #606266;
}

.auth-switch a {
  color: var(--primary-color);
  text-decoration: none;
  font-weight: bold;
  transition: color 0.3s;
}

.auth-switch a:hover {
  color: #66b1ff;
}
</style>
