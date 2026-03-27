from django.db import models
from django.contrib.auth.models import User

class StyleDictionary(models.Model):
    """风格词典表：内置风格词、分类、默认参数、元数据"""
    name = models.CharField(max_length=100, verbose_name="风格名称")
    category = models.CharField(max_length=50, verbose_name="分类")
    builtin_words = models.TextField(verbose_name="内置风格词", help_text="以逗号分隔")
    default_params = models.JSONField(verbose_name="默认参数", default=dict)
    metadata = models.JSONField(verbose_name="元数据", default=dict)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'style_dictionary'
        indexes = [
            models.Index(fields=['category']),
        ]

class CustomDictionary(models.Model):
    """自定义词典表：用户ID、词典ID、特征词、权重、版本记录、创建时间"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="用户")
    name = models.CharField(max_length=100, verbose_name="词典名称")
    feature_words = models.JSONField(verbose_name="特征词及权重", default=dict) # {"word": weight}
    version_records = models.JSONField(verbose_name="版本记录", default=list)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'custom_dictionary'
        indexes = [
            models.Index(fields=['user']),
        ]

class TransferRecord(models.Model):
    """转换记录表：用户ID、词典ID、原始文本、转换文本、风格参数、时间、多模态来源"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="用户")
    dictionary = models.ForeignKey(CustomDictionary, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="使用词典")
    original_text = models.TextField(verbose_name="原始文本")
    transferred_text = models.TextField(verbose_name="转换文本", blank=True, null=True)
    style_params = models.JSONField(verbose_name="风格参数", default=dict)
    multimodal_source = models.CharField(max_length=50, default="text", verbose_name="多模态来源", help_text="text/audio/video")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'transfer_record'
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['created_at']),
        ]

class SystemLog(models.Model):
    """系统日志表：操作日志、错误日志、用户反馈数据"""
    LOG_TYPES = (
        ('operation', '操作日志'),
        ('error', '错误日志'),
        ('feedback', '用户反馈'),
    )
    log_type = models.CharField(max_length=20, choices=LOG_TYPES, verbose_name="日志类型")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    content = models.TextField(verbose_name="日志内容")
    metadata = models.JSONField(verbose_name="附加数据", default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'system_log'
        indexes = [
            models.Index(fields=['log_type']),
            models.Index(fields=['created_at']),
        ]
