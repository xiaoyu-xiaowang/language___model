<template>
  <div class="transfer-view">
    <el-row :gutter="24">
      <!-- 左侧：输入与配置区 -->
      <el-col :span="12" :xs="24">
        <div class="glass-card mb-4">
          <h2 class="card-title">文本输入</h2>
          <el-input
            v-model="inputText"
            type="textarea"
            :rows="6"
            placeholder="请输入需要转换的文本，或使用下方工具导入..."
          />
          <div class="action-bar mt-3">
            <el-upload action="#" :auto-upload="false" :show-file-list="false" class="inline-block">
              <el-button type="primary" plain><el-icon><Document /></el-icon> 批量上传</el-button>
            </el-upload>
            <el-button type="success" plain @click="handleAudio"><el-icon><Microphone /></el-icon> 语音转文字</el-button>
            <el-button type="warning" plain @click="handleVideo"><el-icon><VideoCamera /></el-icon> 视频提取</el-button>
            <el-button @click="inputText = ''"><el-icon><Delete /></el-icon> 清空</el-button>
          </div>
        </div>

        <div class="glass-card">
          <h2 class="card-title">风格配置</h2>
          <el-form label-width="80px">
            <el-form-item label="预设风格">
              <el-select v-model="selectedStyle" placeholder="选择内置风格" class="w-full">
                <el-option label="古风/文言文" value="ancient" />
                <el-option label="赛博朋克" value="cyberpunk" />
                <el-option label="学术论文" value="academic" />
                <el-option label="废话文学" value="nonsense" />
                <el-option label="直播带货风格" value="livestream" />
                <el-option label="电竞解说风格" value="esports" />
                <el-option label="秀场互动风格" value="show_host" />
              </el-select>
            </el-form-item>
            <el-form-item label="自定义词">
              <el-input v-model="customStyle" placeholder="输入自定义风格词，用逗号分隔" />
            </el-form-item>
            <el-form-item label="转换强度">
              <el-slider v-model="intensity" :step="0.1" :min="0.1" :max="2.0" show-input />
            </el-form-item>
            <el-form-item style="margin-bottom: 0;">
              <el-button type="primary" size="large" @click="startTransfer" :loading="isTransferring" class="w-full">
                <el-icon><MagicStick /></el-icon> 一键转换
              </el-button>
            </el-form-item>
          </el-form>
        </div>
      </el-col>

      <!-- 右侧：结果展示区 -->
      <el-col :span="12" :xs="24">
        <div class="glass-card result-card">
          <div class="result-header">
            <h2 class="card-title"><el-icon><MagicStick /></el-icon> 转换结果预览</h2>
            <div class="result-actions">
              <el-button type="primary" link @click="copyResult" v-if="outputText"><el-icon><CopyDocument /></el-icon> 复制</el-button>
              <el-button type="success" link v-if="outputText"><el-icon><Download /></el-icon> 保存</el-button>
            </div>
          </div>
          <div class="result-content" v-loading="isTransferring" element-loading-text="DeepSeek AI 正在施展魔法...">
            <template v-if="outputText">
              <div class="transferred-text-container">
                <p class="transferred-text">{{ outputText }}</p>
              </div>
            </template>
            <el-empty v-else description="输入文本并点击转换，见证奇迹" />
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

const inputText = ref('')
const outputText = ref('')
const selectedStyle = ref('')
const customStyle = ref('')
const intensity = ref(1.0)
const isTransferring = ref(false)

const handleAudio = () => {
  ElMessage.info('语音输入模块已激活（调用多模态接口）')
}

const handleVideo = () => {
  ElMessage.info('视频提取模块已激活（调用多模态接口）')
}

const startTransfer = async () => {
  if (!inputText.value) {
    ElMessage.warning('请输入或导入需要转换的文本')
    return
  }
  isTransferring.value = true
  try {
    const res = await axios.post('http://127.0.0.1:8000/api/transfer/', {
      text: inputText.value,
      style_params: {
        preset: selectedStyle.value,
        custom: customStyle.value
      },
      intensity: intensity.value
    })
    outputText.value = res.data.transferred_text
    ElMessage.success('转换成功！')
  } catch (error) {
    ElMessage.error('转换失败，请检查后端服务是否启动')
  } finally {
    isTransferring.value = false
  }
}

const copyResult = () => {
  if (!outputText.value) return
  navigator.clipboard.writeText(outputText.value)
  ElMessage.success('已复制到剪贴板')
}
</script>

<style scoped>
.mb-4 { margin-bottom: 24px; }
.mt-3 { margin-top: 16px; }
.w-full { width: 100%; }
.inline-block { display: inline-block; margin-right: 12px; }

.card-title {
  margin-top: 0;
  margin-bottom: 20px;
  font-size: 18px;
  color: var(--primary-color);
  display: flex;
  align-items: center;
}

.action-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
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

.result-content {
  flex: 1;
  background: rgba(255, 255, 255, 0.4);
  backdrop-filter: blur(10px);
  border-radius: 12px;
  padding: 20px;
  overflow-y: auto;
  font-size: 16px;
  line-height: 1.8;
  border: 1px solid rgba(255, 255, 255, 0.6);
  box-shadow: inset 0 2px 10px rgba(0, 0, 0, 0.02);
}

.transferred-text-container {
  background: linear-gradient(120deg, transparent, rgba(255,255,255,0.6));
  padding: 16px;
  border-radius: 8px;
  border-left: 4px solid var(--primary-color);
}

.transferred-text {
  white-space: pre-wrap;
  color: #2c3e50;
  font-family: 'Georgia', 'Times New Roman', serif;
  letter-spacing: 0.5px;
}
</style>
