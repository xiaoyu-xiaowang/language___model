<template>
  <div class="live-stream-view">
    <el-row :gutter="24">
      <!-- 左侧：输入与配置区 -->
      <el-col :span="12" :xs="24">
        <div class="glass-card mb-4">
          <h2 class="card-title">
            <el-icon><Microphone /></el-icon> 原始文本输入
          </h2>
          <el-input
            v-model="inputText"
            type="textarea"
            :rows="6"
            placeholder="请输入产品的客观描述或基础脚本内容..."
          />
          <div class="action-bar mt-3">
            <el-button type="primary" plain @click="loadSample"><el-icon><Document /></el-icon> 加载示例商品</el-button>
            <el-button @click="inputText = ''"><el-icon><Delete /></el-icon> 清空</el-button>
          </div>
        </div>

        <div class="glass-card">
          <h2 class="card-title">
            <el-icon><Setting /></el-icon> 直播风格配置
          </h2>
          <el-form label-width="100px" label-position="left">
            <el-form-item label="直播类型">
              <el-radio-group v-model="liveType" class="w-full">
                <el-radio-button label="带货（疯狂安利）">带货直播</el-radio-button>
                <el-radio-button label="秀场（才艺互动）">秀场互动</el-radio-button>
                <el-radio-button label="游戏（激情解说）">电竞解说</el-radio-button>
                <el-radio-button label="知识（干货分享）">知识分享</el-radio-button>
              </el-radio-group>
            </el-form-item>
            
            <el-form-item label="主播人设">
              <el-select v-model="hostPersona" placeholder="选择主播人设风格" class="w-full">
                <el-option-group label="常规带货人设">
                  <el-option label="激情咆哮型（适合大促）" value="激情咆哮型，语速快，充满煽动力，经常说'家人们'、'买它'" />
                  <el-option label="知心大姐型（娓娓道来）" value="知心大姐型，语气温柔，像和朋友聊天一样，重点讲使用体验" />
                  <el-option label="专业测评型（数据说话）" value="专业测评型，客观冷静，用数据和成分说话，让人信服" />
                  <el-option label="幽默搞笑型（段子连篇）" value="幽默搞笑型，喜欢抛梗，在笑声中植入信息" />
                </el-option-group>
                <el-option-group label="三角洲行动">
                  <el-option label="干员：红狼（战术指挥）" value="三角洲行动红狼，语气硬朗、冷酷、战术素养极高，像下达作战指令一样介绍，带军事术语" />
                  <el-option label="干员：牧羊人（沉稳可靠）" value="三角洲行动牧羊人，语气沉稳、老练、让人安心，像老兵传授经验，强调可靠性和实用性" />
                  <el-option label="干员：骇客（科技极客）" value="三角洲行动骇客，语速快、充满科技感，像极客分析代码一样解析产品，充满赛博朋克风" />
                  <el-option label="BOSS：黑寡妇（高冷傲慢）" value="三角洲行动BOSS黑寡妇，语气高冷、傲慢、充满压迫感，带有俯视众生的女王范，强调产品的独一无二" />
                  <el-option label="BOSS：疯狗（癫狂混乱）" value="三角洲行动BOSS疯狗，语气癫狂、混乱、充满破坏欲，像个疯子一样狂热地推销，充满爆发力" />
                </el-option-group>
              </el-select>
            </el-form-item>

            <el-form-item label="互动话术">
              <el-checkbox-group v-model="interactions">
                <el-checkbox label="催单/逼单（倒计时）" />
                <el-checkbox label="感谢打赏/关注" />
                <el-checkbox label="引导扣波666" />
                <el-checkbox label="抽奖/发福袋预告" />
              </el-checkbox-group>
            </el-form-item>

            <el-form-item label="情绪渲染">
              <el-slider v-model="emotionIntensity" :step="1" :min="1" :max="10" show-stops />
              <div class="slider-labels">
                <span>平淡客观</span>
                <span>极致夸张</span>
              </div>
            </el-form-item>

            <el-form-item style="margin-bottom: 0;">
              <el-button type="danger" size="large" @click="startTransfer" :loading="isTransferring" class="w-full generate-btn">
                <el-icon><VideoPlay /></el-icon> 一键生成直播脚本
              </el-button>
            </el-form-item>
          </el-form>
        </div>
      </el-col>

      <!-- 右侧：结果展示区 -->
      <el-col :span="12" :xs="24">
        <div class="glass-card result-card">
          <div class="result-header">
            <h2 class="card-title"><el-icon><DocumentCopy /></el-icon> 直播脚本预览</h2>
            <div class="result-actions">
              <el-button type="primary" link @click="copyResult" v-if="outputText"><el-icon><CopyDocument /></el-icon> 复制提词器</el-button>
            </div>
          </div>
          
          <div class="result-content teleprompter-style" v-loading="isTransferring" element-loading-text="正在为您撰写爆款脚本...">
            <div class="teleprompter-container">
              <div class="live-status">
                <span class="recording-dot"></span> LIVE
                <span class="viewer-count"><el-icon><User /></el-icon> 10w+</span>
              </div>
              <div class="script-text-scroll">
                <template v-if="outputText">
                  <div class="script-text" v-html="formattedOutput"></div>
                </template>
                <el-empty v-else description="配置参数并生成，让您的直播间人气爆棚！" />
              </div>
            </div>
          </div>
        </div>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { ElMessage } from 'element-plus'
import axios from 'axios'

const inputText = ref('')
const outputText = ref('')
const liveType = ref('带货（疯狂安利）')
const hostPersona = ref('激情咆哮型，语速快，充满煽动力，经常说\'家人们\'、\'买它\'')
const interactions = ref(['催单/逼单（倒计时）', '引导扣波666'])
const emotionIntensity = ref(8)
const isTransferring = ref(false)

const loadSample = () => {
  inputText.value = "这款保温杯采用316不锈钢材质，容量500ml。保温效果好，可以保温24小时，保冷12小时。盖子带温度显示。现在原价99，今天特价39.9元，库存只有500个。"
}

const formattedOutput = computed(() => {
  if (!outputText.value) return ''
  // 简单的格式化，把括号里的动作提示变成高亮样式
  let text = outputText.value
  text = text.replace(/【(.*?)】/g, '<span class="action-cue">【$1】</span>')
  text = text.replace(/\((.*?)\)/g, '<span class="action-cue">($1)</span>')
  text = text.replace(/（(.*?)）/g, '<span class="action-cue">（$1）</span>')
  return text.replace(/\n/g, '<br>')
})

const startTransfer = async () => {
  if (!inputText.value) {
    ElMessage.warning('请输入需要转换的基础内容')
    return
  }
  isTransferring.value = true
  
  const customPrompt = `
    目标：将以下文本改写为【${liveType.value}】风格的直播脚本。
    主播人设：${hostPersona.value}
    需要包含的互动元素：${interactions.value.join('、')}
    情绪夸张程度（1-10）：${emotionIntensity.value}
    
    要求：
    1. 语言要极具口语化、感染力，适合直播时直接口播。
    2. 请在适当的地方用【】或()标注出主播的动作、表情或音效提示（例如：【拍桌子】、【音效：倒计时】）。
    3. 结构清晰，包含开场抓人、痛点引入、产品展示、互动和逼单。
  `

  try {
    const res = await axios.post('http://127.0.0.1:8000/api/transfer/', {
      text: inputText.value,
      style_params: {
        custom: customPrompt
      },
      intensity: emotionIntensity.value / 5 // 将1-10映射到0.2-2.0
    })
    outputText.value = res.data.transferred_text
    ElMessage.success('脚本生成成功！')
  } catch (error) {
    ElMessage.error('生成失败，请检查后端服务')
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

.card-title {
  margin-top: 0;
  margin-bottom: 20px;
  font-size: 18px;
  color: var(--primary-color);
  display: flex;
  align-items: center;
  gap: 8px;
}

.action-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
}

.slider-labels {
  display: flex;
  justify-content: space-between;
  width: 100%;
  margin-top: -10px;
  font-size: 12px;
  color: #909399;
}

.generate-btn {
  background: linear-gradient(45deg, #ff4b2b, #ff416c);
  border: none;
  font-size: 16px;
  font-weight: bold;
  letter-spacing: 2px;
  transition: transform 0.2s, box-shadow 0.2s;
}

.generate-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(255, 65, 108, 0.4);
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
  height: 550px; /* 固定高度，不再使用min-height */
  background: #1a1a1a;
  border-radius: 12px;
  padding: 0;
  overflow: hidden; /* 防止外层滚动 */
  display: flex;
  flex-direction: column;
  box-shadow: inset 0 0 20px rgba(0,0,0,0.8);
  position: relative; /* 添加相对定位，作为绝对定位子元素的参考 */
}

.teleprompter-container {
  padding: 20px;
  height: 100%;
  position: relative;
  display: flex;
  flex-direction: column;
  box-sizing: border-box; /* 确保padding不会撑破高度 */
  overflow: hidden; /* 防止溢出 */
}

.live-status {
  position: absolute;
  top: 15px;
  right: 20px;
  display: flex;
  align-items: center;
  gap: 10px;
  color: white;
  font-weight: bold;
  font-family: Arial, sans-serif;
  background: rgba(0,0,0,0.5);
  padding: 4px 12px;
  border-radius: 20px;
  z-index: 10;
}

.recording-dot {
  width: 10px;
  height: 10px;
  background-color: #ff4757;
  border-radius: 50%;
  animation: blink 1s infinite;
}

@keyframes blink {
  0% { opacity: 1; }
  50% { opacity: 0; }
  100% { opacity: 1; }
}

.script-text-scroll {
  flex: 1;
  overflow-y: auto; /* 关键：开启Y轴滚动 */
  margin-top: 40px; /* 给顶部的 live-status 留出空间 */
  padding-right: 10px;
  height: calc(100% - 40px); /* 明确限制滚动区域高度 */
}

.script-text {
  color: #ffffff;
  font-size: 24px;
  line-height: 1.8;
  font-family: 'PingFang SC', 'Microsoft YaHei', sans-serif;
  text-shadow: 1px 1px 2px rgba(0,0,0,0.8);
  padding-bottom: 20px;
}

:deep(.action-cue) {
  color: #feca57;
  font-size: 20px;
  font-style: italic;
  background: rgba(254, 202, 87, 0.1);
  padding: 2px 6px;
  border-radius: 4px;
  margin: 0 4px;
}

/* 提词器滚动条 */
.script-text-scroll::-webkit-scrollbar {
  width: 6px;
}
.script-text-scroll::-webkit-scrollbar-track {
  background: rgba(0, 0, 0, 0.2);
  border-radius: 3px;
}
.script-text-scroll::-webkit-scrollbar-thumb {
  background: rgba(255, 255, 255, 0.3);
  border-radius: 3px;
}
.script-text-scroll::-webkit-scrollbar-thumb:hover {
  background: rgba(255, 255, 255, 0.5);
}
</style>