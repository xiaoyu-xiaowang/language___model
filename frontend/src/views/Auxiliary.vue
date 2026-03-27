<template>
  <div class="auxiliary-view">
    <el-tabs type="border-card" class="glass-card">
      <!-- 历史记录子模块 -->
      <el-tab-pane>
        <template #label>
          <span class="custom-tabs-label">
            <el-icon><Document /></el-icon> 历史转换记录
          </span>
        </template>
        <div class="filter-bar mb-4">
          <el-input v-model="searchQuery" placeholder="搜索原文本或结果..." style="width: 300px">
            <template #prefix><el-icon><Search /></el-icon></template>
          </el-input>
          <el-button type="danger" plain style="margin-left: 16px">批量删除</el-button>
        </div>
        <el-table :data="historyData" style="width: 100%" v-loading="loadingHistory">
          <el-table-column prop="time" label="时间" width="180" />
          <el-table-column prop="original" label="原始文本" show-overflow-tooltip />
          <el-table-column prop="result" label="转换结果" show-overflow-tooltip />
          <el-table-column prop="style" label="使用风格" width="120" />
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="scope">
              <el-button type="primary" link>重新转换</el-button>
              <el-button type="danger" link>删除</el-button>
            </template>
          </el-table-column>
        </el-table>
        <div class="pagination mt-4" style="text-align: right">
          <el-pagination background layout="prev, pager, next" :total="50" />
        </div>
      </el-tab-pane>

      <!-- 词典管理子模块 -->
      <el-tab-pane>
        <template #label>
          <span class="custom-tabs-label">
            <el-icon><FolderOpened /></el-icon> 自定义词典管理
          </span>
        </template>
        <el-table :data="dictData" style="width: 100%" v-loading="loadingDict">
          <el-table-column prop="name" label="词典名称" />
          <el-table-column prop="wordsCount" label="特征词数量" width="120" />
          <el-table-column prop="updateTime" label="最后更新" width="180" />
          <el-table-column label="权限状态" width="120">
            <template #default="scope">
              <el-tag :type="scope.row.isPublic ? 'success' : 'info'">{{ scope.row.isPublic ? '公开' : '私有' }}</el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="250">
            <template #default="scope">
              <el-button type="primary" link>导出</el-button>
              <el-button type="success" link>分享链接</el-button>
              <el-button type="warning" link>权限</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>

      <!-- 用户反馈子模块 -->
      <el-tab-pane>
        <template #label>
          <span class="custom-tabs-label">
            <el-icon><ChatDotSquare /></el-icon> 问题反馈
          </span>
        </template>
        <div style="max-width: 600px; margin: 0 auto; padding: 20px 0;">
          <el-form label-position="top">
            <el-form-item label="问题描述">
              <el-input type="textarea" :rows="4" placeholder="请详细描述您遇到的问题或建议..." v-model="feedbackText" />
            </el-form-item>
            <el-form-item label="截图上传">
              <el-upload action="#" list-type="picture-card" :auto-upload="false">
                <el-icon><Plus /></el-icon>
              </el-upload>
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="submitFeedback">提交反馈</el-button>
            </el-form-item>
          </el-form>
        </div>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import axios from 'axios'

const searchQuery = ref('')
const feedbackText = ref('')
const loadingHistory = ref(false)
const loadingDict = ref(false)

const historyData = ref([])
const dictData = ref([])

const fetchHistory = async () => {
  loadingHistory.value = true
  try {
    const res = await axios.get('http://127.0.0.1:8000/api/records/')
    historyData.value = res.data.map(item => ({
      id: item.id,
      time: new Date(item.created_at).toLocaleString(),
      original: item.original_text,
      result: item.transferred_text,
      style: item.style_params?.preset || item.style_params?.custom || '默认'
    }))
  } catch (error) {
    ElMessage.error('获取历史记录失败')
  } finally {
    loadingHistory.value = false
  }
}

const fetchDicts = async () => {
  loadingDict.value = true
  try {
    const res = await axios.get('http://127.0.0.1:8000/api/dictionaries/')
    dictData.value = res.data.map(item => ({
      id: item.id,
      name: item.name,
      wordsCount: Object.keys(item.feature_words || {}).length,
      updateTime: new Date(item.created_at).toLocaleString(),
      isPublic: true
    }))
  } catch (error) {
    ElMessage.error('获取词典失败')
  } finally {
    loadingDict.value = false
  }
}

onMounted(() => {
  fetchHistory()
  fetchDicts()
})

const submitFeedback = async () => {
  if (!feedbackText.value) {
    ElMessage.warning('请输入反馈内容')
    return
  }
  try {
    await axios.post('http://127.0.0.1:8000/api/feedback/', {
      content: feedbackText.value,
      metadata: { source: 'frontend' }
    })
    ElMessage.success('反馈提交成功，感谢您的支持！')
    feedbackText.value = ''
  } catch (error) {
    ElMessage.error('提交失败')
  }
}
</script>

<style scoped>
.mb-4 { margin-bottom: 24px; }
.mt-4 { margin-top: 16px; }

.custom-tabs-label {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 16px;
  font-weight: 500;
}

:deep(.el-tabs__nav-wrap) {
  border-radius: 12px 12px 0 0;
  background: rgba(255, 255, 255, 0.4);
}

:deep(.el-tabs__item.is-active) {
  background: rgba(255, 255, 255, 0.8);
}
</style>
