# 多模态文本风格转换系统 (Multimodal Text Style Transfer System)

本项目为多模态文本风格智能转换与自定义词典训练平台，采用前后端分离架构。
- 前端：Vue3 + Vite + Element Plus，支持响应式布局和现代化交互。
- 后端：Python + Django + Django REST Framework + MySQL，提供高效的 RESTful API。
- 特色：预留 AI 模型嵌入接口，独立集成 DeepSeek API 测试模块，覆盖文本风格转换、自定义词典训练、多模态文字提取、API 测试四大场景。

## 目录结构
- `/frontend`：前端 Vue3 源码
- `/backend`：后端 Django 源码
- `requirements.txt`：后端依赖清单

---

## 🚀 快速启动指南

### 1. 启动后端 (Django)

**环境要求：** Python 3.8+

```bash
# 1. 进入后端目录
cd backend

# 2. 安装依赖
pip install -r ../requirements.txt

# 3. 数据库配置
# 默认在 backend/backend/settings.py 中配置了 MySQL，请确保本地 MySQL 已启动，并创建数据库 `style_transfer_db`。
# 如果你想快速测试，可以将 settings.py 中的 DATABASES 切换回 SQLite3。

# 4. 执行数据库迁移
python manage.py makemigrations core
python manage.py migrate

# 5. 启动服务
python manage.py runserver 0.0.0.0:8000
```
后端接口文档基地址：`http://127.0.0.1:8000/api/`

### 2. 启动前端 (Vue3)

**环境要求：** Node.js 18+

```bash
# 1. 进入前端目录
cd frontend

# 2. 安装依赖
npm install

# 3. 启动开发服务器
npm run dev
```
前端访问地址：`http://localhost:5173/`

---

## 📖 核心功能与开发说明

### 前端功能说明
1. **风格转换界面 (`/transfer`)**：支持文本输入、文件上传（UI预留）、音视频文字提取（接口预留）。可配置内置/自定义风格和转换强度，结果支持一键复制。
2. **自定义词典训练界面 (`/dictionary`)**：支持特征词录入和权重配置，一键启动模拟训练，并实时展示进度条与占位图表。
3. **DeepSeek API 独立测试界面 (`/api-test`)**：纯前端与后端代理结合，支持配置密钥、选择模型、设置参数并发送 Prompt，实时展示 JSON 响应。
4. **辅助功能综合界面 (`/auxiliary`)**：包含历史记录查询、自定义词典管理（导出、分享预留）、用户反馈提交功能。

### 后端 API 接口说明
所有 AI 核心逻辑（风格转换、词典训练、多模态解析）均已通过 `views.py` 预留标准 RESTful 接口与 mock 响应。

| 接口名称 | Method | 路由 | 说明 |
| --- | --- | --- | --- |
| 风格转换 | POST | `/api/transfer/` | 接收文本和风格参数，返回转换后的文本（预留AI模型调用点） |
| 启动训练 | POST | `/api/train/` | 接收特征词数据，返回训练任务 ID |
| 训练进度 | GET | `/api/train/progress/` | 查询当前训练任务进度 |
| API代理 | POST | `/api/deepseek/` | 安全透传请求至 DeepSeek 官方 API，防止前端暴露 Key |
| 多模态提取 | POST | `/api/multimodal/extract/` | 处理语音/视频流，返回文本（对接第三方服务预留） |
| 提交反馈 | POST | `/api/feedback/` | 将用户问题反馈存入数据库 |

### 数据库设计 (MySQL)
使用 Django ORM 构建，具体模型见 `backend/core/models.py`：
- `StyleDictionary`: 风格词典表
- `CustomDictionary`: 自定义词典表
- `TransferRecord`: 转换记录表（包含外键关联和复合索引）
- `SystemLog`: 系统日志表（记录操作、错误与反馈）

---

## 🛠 二次开发与模型嵌入说明
1. **嵌入 AI 模型**：打开 `backend/core/views.py`，找到 `style_transfer` 函数中的 `TODO` 注释，引入并实例化你的深度学习/大语言模型，替换 mock 返回逻辑即可。
2. **多模态接口**：`multimodal_extract` 视图已预留了接收音频和视频的逻辑位置，可接入 Whisper 或相关 OCR 服务。
3. **前端样式调整**：全局样式变量统一在 `frontend/src/App.vue` 的 `<style>` 中管理，支持快速替换主题色和阴影效果。
