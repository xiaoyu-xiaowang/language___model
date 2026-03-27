<template>
  <div class="dictionary-view">
    <div class="glass-card mb-4">
      <h2 class="card-title"><el-icon><DataLine /></el-icon> 数据录入与词典管理</h2>
      <el-row :gutter="20">
        <el-col :span="16">
          <el-form inline>
            <el-form-item label="特征词">
              <el-input v-model="newWord" placeholder="输入特征词" />
            </el-form-item>
            <el-form-item label="权重">
              <el-input-number v-model="newWeight" :min="0.1" :max="10" :step="0.1" />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="addWord">添加</el-button>
            </el-form-item>
          </el-form>
        </el-col>
        <el-col :span="8" class="text-right">
          <el-upload action="#" :auto-upload="false" :show-file-list="false" class="inline-block">
            <el-button type="success" plain>导入外部词典 / 文本集</el-button>
          </el-upload>
        </el-col>
      </el-row>

      <div class="table-container">
        <el-table :data="featureWords" style="width: 100%">
          <el-table-column prop="word" label="特征词" />
          <el-table-column prop="weight" label="权重" width="180">
            <template #default="scope">
              <el-slider v-model="scope.row.weight" :min="0.1" :max="10" :step="0.1" />
            </template>
          </el-table-column>
          <el-table-column label="操作" width="120">
            <template #default="scope">
              <el-button type="danger" link @click="removeWord(scope.$index)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>

    <div class="glass-card">
      <h2 class="card-title"><el-icon><Cpu /></el-icon> 词典训练核心模块</h2>
      <div class="training-controls mb-4">
        <el-button type="primary" size="large" @click="startTraining" :disabled="isTraining">
          <el-icon><VideoPlay /></el-icon> 一键启动训练
        </el-button>
        <el-button type="warning" size="large" @click="pauseTraining" :disabled="!isTraining">
          <el-icon><VideoPause /></el-icon> 暂停 / 继续
        </el-button>
        <el-button type="danger" size="large" @click="resetTraining">
          <el-icon><Refresh /></el-icon> 重置
        </el-button>
        <el-button type="info" size="large">
          <el-icon><Clock /></el-icon> 历史版本回溯
        </el-button>
      </div>

      <div class="training-progress flex-1" v-if="trainingStarted">
        <h3>训练进度可视化</h3>
        <el-progress 
          :text-inside="true" 
          :stroke-width="24" 
          :percentage="progress" 
          :status="progress === 100 ? 'success' : ''" 
          striped 
          striped-flow
        />
        <div class="chart-placeholder mt-4">
          <!-- 这里预留Echarts等图表组件展示动态Loss等数据 -->
          <div class="mock-chart">Loss曲线 / 准确率动态监控区域</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import axios from 'axios'

const newWord = ref('')
const newWeight = ref(1.0)
const featureWords = ref([
  { word: '赛博', weight: 2.5 },
  { word: '霓虹', weight: 1.8 }
])

const isTraining = ref(false)
const trainingStarted = ref(false)
const progress = ref(0)
let timer = null

const addWord = () => {
  if (newWord.value) {
    featureWords.value.push({ word: newWord.value, weight: newWeight.value })
    newWord.value = ''
  }
}

const removeWord = (index) => {
  featureWords.value.splice(index, 1)
}

const startTraining = async () => {
  if (featureWords.value.length === 0) {
    ElMessage.warning('请先录入训练数据')
    return
  }
  isTraining.value = true
  trainingStarted.value = true
  progress.value = 0
  
  try {
    // 调用后端接口
    await axios.post('http://127.0.0.1:8000/api/train/', { words: featureWords.value })
    ElMessage.success('训练任务已提交')
    
    // 模拟进度条
    timer = setInterval(() => {
      progress.value += Math.floor(Math.random() * 10) + 5
      if (progress.value >= 100) {
        progress.value = 100
        isTraining.value = false
        clearInterval(timer)
        ElMessage.success('训练完成，词典已生成！')
      }
    }, 500)
  } catch (error) {
    ElMessage.error('训练启动失败')
    isTraining.value = false
  }
}

const pauseTraining = () => {
  ElMessage.info('训练已暂停')
  isTraining.value = false
  if (timer) clearInterval(timer)
}

const resetTraining = () => {
  progress.value = 0
  trainingStarted.value = false
  isTraining.value = false
  if (timer) clearInterval(timer)
}
</script>

<style scoped>
.mb-4 { margin-bottom: 24px; }
.mt-4 { margin-top: 24px; }
.text-right { text-align: right; }
.inline-block { display: inline-block; }

.card-title {
  margin-top: 0;
  margin-bottom: 20px;
  font-size: 18px;
  color: var(--primary-color);
  display: flex;
  align-items: center;
  gap: 8px;
}

.training-controls {
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
}

.chart-placeholder {
  height: 200px;
  background: linear-gradient(135deg, rgba(255,255,255,0.4), rgba(255,255,255,0.1));
  backdrop-filter: blur(10px);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px dashed rgba(64, 158, 255, 0.5);
  box-shadow: inset 0 2px 10px rgba(0,0,0,0.02);
}

.mock-chart {
  color: var(--primary-color);
  font-size: 16px;
  letter-spacing: 2px;
  font-weight: bold;
}
</style>
