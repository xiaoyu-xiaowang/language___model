from rest_framework import viewsets, status
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.conf import settings
from .models import StyleDictionary, CustomDictionary, TransferRecord, SystemLog
from .serializers import (
    UserSerializer, StyleDictionarySerializer, CustomDictionarySerializer,
    TransferRecordSerializer, SystemLogSerializer
)
import time
import requests

@api_view(['POST'])
def register_user(request):
    username = request.data.get('username')
    password = request.data.get('password')
    email = request.data.get('email', '')
    
    if not username or not password:
        return Response({'error': '请提供用户名和密码'}, status=status.HTTP_400_BAD_REQUEST)
        
    if User.objects.filter(username=username).exists():
        return Response({'error': '用户名已存在'}, status=status.HTTP_400_BAD_REQUEST)
        
    # 创建用户，并自动保存到关联的数据库中 (MySQL或SQLite取决于settings配置)
    user = User.objects.create_user(username=username, password=password, email=email)
    
    return Response({
        'status': 'success', 
        'message': '注册成功',
        'user': {
            'id': user.id,
            'username': user.username
        }
    })

@api_view(['POST'])
def login_user(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username, password=password)
    if user is not None:
        login(request, user)
        return Response({
            'status': 'success',
            'message': '登录成功',
            'user': {'id': user.id, 'username': user.username}
        })
    else:
        return Response({'error': '用户名或密码错误'}, status=status.HTTP_401_UNAUTHORIZED)

@api_view(['POST'])
def logout_user(request):
    logout(request)
    return Response({'status': 'success', 'message': '已登出'})

class TransferRecordViewSet(viewsets.ModelViewSet):
    queryset = TransferRecord.objects.all().order_by('-created_at')
    serializer_class = TransferRecordSerializer

    def get_queryset(self):
        # 如果需要过滤当前用户
        return self.queryset

class CustomDictionaryViewSet(viewsets.ModelViewSet):
    queryset = CustomDictionary.objects.all().order_by('-created_at')
    serializer_class = CustomDictionarySerializer

    def get_queryset(self):
        return self.queryset

@api_view(['POST'])
def style_transfer(request):
    """
    风格转换接口（已真实接入 DeepSeek AI 模型）
    """
    data = request.data
    original_text = data.get('text', '')
    style_params = data.get('style_params', {})
    intensity = data.get('intensity', 1.0)
    
    preset = style_params.get('preset', '')
    custom = style_params.get('custom', '')
    
    # 确定目标风格
    target_style = custom if custom else preset
    if not target_style:
        target_style = "通顺流畅"
        
    # 构造 Prompt
    prompt = f"请将以下文本转换为【{target_style}】风格。转换强度设定为：{intensity}（范围0.1-2.0，越高代表风格化越强烈）。\n要求：只返回转换后的文本，绝对不要输出任何解释、分析或前言后缀。\n\n原文：\n{original_text}"
    
    headers = {
        'Authorization': f"Bearer {getattr(settings, 'DEEPSEEK_API_KEY', '')}",
        'Content-Type': 'application/json'
    }
    
    payload = {
        'model': 'deepseek-chat',
        'messages': [
            {'role': 'system', 'content': '你是一个专业的文本风格转换大师。你严格遵守指令，只输出转换后的文本内容。'},
            {'role': 'user', 'content': prompt}
        ],
        'temperature': min(intensity * 0.7, 2.0), # 动态调整温度以匹配强度
    }
    
    try:
        response = requests.post(
            'https://api.deepseek.com/chat/completions',
            json=payload,
            headers=headers,
            timeout=30
        )
        response.raise_for_status()
        transferred_text = response.json()['choices'][0]['message']['content'].strip()
        
        # 存入数据库
        user, _ = User.objects.get_or_create(username='default_user')
        TransferRecord.objects.create(
            user=user,
            original_text=original_text,
            transferred_text=transferred_text,
            style_params=style_params
        )
        
    except Exception as e:
        transferred_text = f"【模型调用失败】: {str(e)}\n\n(原文本: {original_text})"
    
    return Response({
        'status': 'success',
        'original_text': original_text,
        'transferred_text': transferred_text,
        'style_params': style_params
    })

@api_view(['POST'])
def train_dictionary(request):
    """
    自定义词典训练接口
    接收训练数据（特征词 / 上传文件），返回训练进度和状态
    """
    data = request.data
    words = data.get('words', [])
    
    # 存入数据库
    user, _ = User.objects.get_or_create(username='default_user')
    CustomDictionary.objects.create(
        user=user,
        name=f"自定义词典_{int(time.time())}",
        feature_words={w['word']: w['weight'] for w in words},
    )
    
    return Response({
        'status': 'started',
        'job_id': 'job_mock_12345',
        'message': '训练任务已启动'
    })

@api_view(['GET'])
def get_training_progress(request):
    """查询训练进度"""
    job_id = request.query_params.get('job_id')
    return Response({
        'status': 'training',
        'progress': 100,
        'message': '训练完成'
    })

@api_view(['POST'])
def deepseek_proxy(request):
    """
    DeepSeek API 代理接口
    安全调用 DeepSeek API，避免前端暴露密钥
    """
    DEEPSEEK_API_KEY = getattr(settings, 'DEEPSEEK_API_KEY', '') 
    payload = request.data.get('payload', {})
    
    headers = {
        'Authorization': f'Bearer {DEEPSEEK_API_KEY}',
        'Content-Type': 'application/json'
    }
    
    try:
        response = requests.post(
            'https://api.deepseek.com/chat/completions',
            json=payload,
            headers=headers,
            timeout=60
        )
        return Response(response.json(), status=response.status_code)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
def multimodal_extract(request):
    """多模态辅助接口（语音/视频提取文字）"""
    source_type = request.data.get('type', 'audio')
    time.sleep(1)
    return Response({
        'status': 'success',
        'extracted_text': f"模拟从{source_type}提取的文字内容..."
    })

@api_view(['POST'])
def submit_feedback(request):
    """提交用户反馈"""
    data = request.data
    SystemLog.objects.create(
        log_type='feedback',
        content=data.get('content', ''),
        metadata=data.get('metadata', {})
    )
    return Response({'status': 'success', 'message': '反馈已提交'})
