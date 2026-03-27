<template>
  <div class="auth-container">
    <div class="glass-card auth-card">
      <h2 class="auth-title">创建账号</h2>
      <p class="auth-subtitle">开启您的个性化文本风格之旅</p>
      
      <el-form :model="registerForm" class="auth-form" @keyup.enter="handleRegister">
        <el-form-item>
          <el-input v-model="registerForm.username" placeholder="用户名" :prefix-icon="User" size="large" />
        </el-form-item>
        <el-form-item>
          <el-input v-model="registerForm.email" type="email" placeholder="邮箱地址（选填）" :prefix-icon="Message" size="large" />
        </el-form-item>
        <el-form-item>
          <el-input v-model="registerForm.password" type="password" placeholder="密码" show-password :prefix-icon="Lock" size="large" />
        </el-form-item>
        <el-form-item>
          <el-input v-model="registerForm.confirmPassword" type="password" placeholder="确认密码" show-password :prefix-icon="Lock" size="large" />
        </el-form-item>
        <el-button type="success" size="large" class="w-full auth-btn" @click="handleRegister" :loading="loading">
          注 册
        </el-button>
      </el-form>
      
      <div class="auth-switch">
        已有账号？ <router-link to="/login">返回登录</router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { User, Lock, Message } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import axios from 'axios'

const router = useRouter()
const loading = ref(false)

const registerForm = reactive({ username: '', email: '', password: '', confirmPassword: '' })

const handleRegister = async () => {
  if (!registerForm.username || !registerForm.password) {
    ElMessage.warning('请输入完整信息')
    return
  }
  if (registerForm.password !== registerForm.confirmPassword) {
    ElMessage.warning('两次密码输入不一致')
    return
  }
  loading.value = true
  try {
    await axios.post('http://127.0.0.1:8000/api/auth/register/', {
      username: registerForm.username,
      password: registerForm.password,
      email: registerForm.email
    })
    
    // 注册成功后尝试自动登录
    try {
      const loginRes = await axios.post('http://127.0.0.1:8000/api/auth/login/', {
        username: registerForm.username,
        password: registerForm.password
      })
      localStorage.setItem('user', JSON.stringify(loginRes.data.user))
      ElMessage.success('注册成功，已为您自动登录')
      router.push('/transfer')
    } catch (e) {
      ElMessage.success('注册成功，请登录')
      router.push('/login')
    }
    
  } catch (error) {
    ElMessage.error(error.response?.data?.error || '注册失败')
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
  color: #67c23a; /* 使用绿色以区分登录页 */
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
