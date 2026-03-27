<template>
  <div class="api-test-view">
    <el-row :gutter="24">
      <!-- 配置与请求区 -->
      <el-col :span="12" :xs="24">
        <div class="glass-card mb-4">
          <h2 class="card-title"><el-icon><Key /></el-icon> 接口配置</h2>
          <el-form label-position="top">
            <el-form-item label="API 密钥 (已在后端安全托管)">
              <el-input v-model="apiKey" type="password" show-password disabled placeholder="sk-******************************" />
            </el-form-item>
            <el-form-item label="模型选择">
              <el-select v-model="selectedModel" class="w-full">
                <el-option label="deepseek-chat" value="deepseek-chat" />
                <el-option label="deepseek-coder" value="deepseek-coder" />
              </el-select>
            </el-form-item>
            <el-row :gutter="20">
              <el-col :span="12">
                <el-form-item label="Temperature">
                  <el-slider v-model="temperature" :min="0" :max="2" :step="0.1" show-input />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="Max Tokens">
                  <el-input-number v-model="maxTokens" :min="1" :max="8000" class="w-full" />
                </el-form-item>
              </el-col>
            </el-row>
          </el-form>
        </div>

        <div class="glass-card">
          <h2 class="card-title"><el-icon><ChatLineRound /></el-icon> 发送请求</h2>
          <el-input
            v-model="promptText"
            type="textarea"
            :rows="6"
            placeholder="输入 Prompt..."
            class="mb-4"
          />
          <el-button type="primary" size="large" class="w-full" @click="sendRequest" :loading="isRequesting">
            <el-icon><Position /></el-icon> 发送至 DeepSeek
          </el-button>
        </div>
      </el-col>

      <!-- 响应结果区 -->
      <el-col :span="12" :xs="24">
        <div class="glass-card result-card">
          <div class="result-header">
            <h2 class="card-title">响应结果</h2>
            <el-button type="primary" link @click="copyResponse"><el-icon><CopyDocument /></el-icon> 复制</el-button>
          </div>
          <div class="response-container" v-loading="isRequesting">
            <pre v-if="responseText" class="json-viewer">{{ responseText }}</pre>
            <el-empty v-else description="等待响应..." />
          </div>
        </div>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import axios from 'axios'

const apiKey = ref('sk-32966fc186af40ab9471418e0536a473')
const selectedModel = ref('deepseek-chat')
const temperature = ref(1.0)
const maxTokens = ref(2048)
const promptText = ref('')
const responseText = ref('')
const isRequesting = ref(false)

const sendRequest = async () => {
  if (!promptText.value) {
    ElMessage.warning('请输入Prompt内容')
    return
  }
  
  isRequesting.value = true
  responseText.value = ''
  
  try {
    const payload = {
      model: selectedModel.value,
      messages: [{ role: 'user', content: promptText.value }],
      temperature: temperature.value,
      max_tokens: maxTokens.value
    }

    // 通过后端代理请求，避免前端跨域和密钥暴露（尽管这里允许手动输入测试）
    const res = await axios.post('http://127.0.0.1:8000/api/deepseek/', {
      api_key: apiKey.value,
      payload: payload
    })
    
    responseText.value = JSON.stringify(res.data, null, 2)
    ElMessage.success('请求成功')
  } catch (error) {
    responseText.value = JSON.stringify(error.response?.data || error.message, null, 2)
    ElMessage.error('请求失败')
  } finally {
    isRequesting.value = false
  }
}

const copyResponse = () => {
  if (!responseText.value) return
  navigator.clipboard.writeText(responseText.value)
  ElMessage.success('已复制到剪贴板')
}
</script>

<style scoped>
.mb-4 { margin-bottom: 24px; }
.w-full { width: 100%; }

.card-title {
  margin-top: 0;
  margin-bottom: 20px;
  font-size: 18px;
  color: var(--primary-color);
  display: flex;
  align-items: center;
  gap: 8px;
}

.result-card {
  height: 100%;
  display: flex;
  flex-direction: column;
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.response-container {
  flex: 1;
  min-height: 500px;
  background: #1e1e1e;
  border-radius: 12px;
  padding: 20px;
  overflow-y: auto;
  color: #d4d4d4;
  box-shadow: inset 0 4px 10px rgba(0,0,0,0.5);
  border: 1px solid #333;
}

.json-viewer {
  margin: 0;
  font-family: 'Consolas', 'Fira Code', 'Courier New', monospace;
  white-space: pre-wrap;
  word-wrap: break-word;
  font-size: 14px;
  line-height: 1.6;
}
</style>
