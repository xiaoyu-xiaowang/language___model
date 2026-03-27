<template>
  <div class="app-container">
    <!-- 顶部导航栏 -->
    <header class="app-header">
      <div class="logo">
        <el-icon :size="28" color="#409EFC"><Monitor /></el-icon>
        <span class="logo-text">多风格转换系统</span>
      </div>
      
      <nav class="nav-menu">
        <router-link to="/transfer" class="nav-item" active-class="active">
          <el-icon><EditPen /></el-icon> <span>风格转换</span>
        </router-link>
        <router-link to="/live-stream" class="nav-item" active-class="active">
          <el-icon><VideoCamera /></el-icon> <span>直播脚本</span>
        </router-link>
        <router-link to="/dictionary" class="nav-item" active-class="active">
          <el-icon><Collection /></el-icon> <span>词典训练</span>
        </router-link>
        <router-link to="/api-test" class="nav-item" active-class="active">
          <el-icon><Connection /></el-icon> <span>API测试</span>
        </router-link>
        <router-link to="/auxiliary" class="nav-item" active-class="active">
          <el-icon><Setting /></el-icon> <span>辅助功能</span>
        </router-link>
      </nav>

      <div class="user-actions">
        <template v-if="user">
          <el-dropdown @command="handleCommand" trigger="click">
            <div class="user-profile">
              <el-avatar :size="36" src="https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png" />
              <span class="user-name">{{ user.username }}</span>
              <el-icon><ArrowDown /></el-icon>
            </div>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="logout">退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </template>
        <template v-else>
          <el-button type="primary" class="login-btn" @click="router.push('/login')">
            登录 / 注册
          </el-button>
        </template>
      </div>
    </header>

    <!-- 主体内容区域 -->
    <main class="main-content">
      <router-view v-slot="{ Component }">
        <transition name="fade" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'

const router = useRouter()
const route = useRoute()
const user = ref(null)

const checkUser = () => {
  const userInfo = localStorage.getItem('user')
  if (userInfo) {
    user.value = JSON.parse(userInfo)
  } else {
    user.value = null
  }
}

onMounted(() => {
  checkUser()
})

watch(() => route.path, () => {
  checkUser()
})

const handleCommand = (command) => {
  if (command === 'logout') {
    localStorage.removeItem('user')
    user.value = null
    ElMessage.success('已退出登录')
    router.push('/login')
  }
}
</script>

<style>
/* 全局样式重置与基础变量 */
:root {
  --primary-color: #409EFF;
  --secondary-color: #a18cd1;
  --accent-color: #fbc2eb;
  --bg-gradient: linear-gradient(-45deg, #f5f7fa, #c3cfe2, #e0c3fc, #8ec5fc);
  --card-bg: rgba(255, 255, 255, 0.7);
  --header-bg: rgba(255, 255, 255, 0.85);
  --shadow-sm: 0 4px 15px rgba(0,0,0,0.05);
  --shadow-md: 0 10px 30px rgba(0,0,0,0.1);
  --radius-md: 16px;
  --radius-lg: 24px;
}

body {
  margin: 0;
  font-family: 'Helvetica Neue', Helvetica, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif;
  background: var(--bg-gradient);
  background-size: 400% 400%;
  animation: gradientBG 15s ease infinite;
  min-height: 100vh;
  color: #303133;
}

@keyframes gradientBG {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}

.app-container {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

/* 顶部导航栏样式 */
.app-header {
  height: 70px;
  background: var(--header-bg);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 40px;
  box-shadow: 0 2px 15px rgba(0,0,0,0.05);
  position: sticky;
  top: 0;
  z-index: 100;
  border-bottom: 1px solid rgba(255, 255, 255, 0.6);
}

.logo {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 22px;
  font-weight: 800;
  background: linear-gradient(120deg, #409EFF, #a18cd1);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  letter-spacing: 1px;
}

.nav-menu {
  display: flex;
  gap: 10px;
}

.nav-item {
  text-decoration: none;
  color: #606266;
  font-size: 16px;
  font-weight: 500;
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 10px 20px;
  border-radius: 12px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
}

.nav-item .el-icon {
  font-size: 18px;
  transition: transform 0.3s ease;
}

.nav-item::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background: linear-gradient(135deg, rgba(64, 158, 255, 0.1), transparent);
  transform: translateY(100%);
  transition: transform 0.3s ease;
  z-index: -1;
  border-radius: 12px;
}

.nav-item:hover::before {
  transform: translateY(0);
}

.nav-item:hover {
  color: var(--primary-color);
}

.nav-item:hover .el-icon {
  transform: scale(1.1);
}

.nav-item.active {
  background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
  color: white;
  box-shadow: 0 4px 15px rgba(64, 158, 255, 0.3);
}

.nav-item.active::before {
  display: none;
}

/* 用户区域 */
.user-actions {
  display: flex;
  align-items: center;
}

.user-profile {
  display: flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
  padding: 6px 12px;
  border-radius: 20px;
  transition: background 0.3s ease;
}

.user-profile:hover {
  background: rgba(0, 0, 0, 0.05);
}

.user-name {
  font-weight: bold;
  color: #303133;
}

.login-btn {
  border-radius: 20px;
  padding: 10px 24px;
  font-weight: bold;
}

/* 主体内容区域 */
.main-content {
  flex: 1;
  padding: 30px 40px;
  box-sizing: border-box;
  max-width: 1600px;
  margin: 0 auto;
  width: 100%;
}

/* 路由切换动画 */
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease, transform 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
  transform: translateY(20px) scale(0.98);
}

/* 全局卡片样式 */
.glass-card {
  background: var(--card-bg);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  border: 1px solid rgba(255, 255, 255, 0.8);
  padding: 30px;
  transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1), box-shadow 0.3s ease;
}

.glass-card:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-md);
  border: 1px solid rgba(255, 255, 255, 1);
}

/* 自定义滚动条 */
::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}
::-webkit-scrollbar-track {
  background: transparent;
}
::-webkit-scrollbar-thumb {
  background: rgba(144, 147, 153, 0.3);
  border-radius: 4px;
}
::-webkit-scrollbar-thumb:hover {
  background: rgba(144, 147, 153, 0.5);
}
</style>