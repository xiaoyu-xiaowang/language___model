-- 创建数据库
CREATE DATABASE IF NOT EXISTS style_transfer_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE style_transfer_db;

-- -----------------------------------------------------
-- 注意：以下表结构为 Django ORM 自动生成的表结构参考。
-- 正常情况下，您只需要在服务器上创建好 `style_transfer_db` 数据库（执行前两行即可），
-- 然后在您的项目后端目录下运行：
-- python manage.py makemigrations core
-- python manage.py migrate
-- Django 会自动为您在数据库中创建以下所有的表结构及外键关联。
-- -----------------------------------------------------

-- 如果您必须手动创建表（不使用 Django migrate），请参考以下 SQL：

/*
-- 1. Django 默认用户表 (简化版参考，实际由 auth_user 接管)
CREATE TABLE `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 2. 风格词典表
CREATE TABLE `style_dictionary` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `category` varchar(50) NOT NULL,
  `builtin_words` longtext NOT NULL,
  `default_params` json NOT NULL,
  `metadata` json NOT NULL,
  `created_at` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `style_dictionary_category_idx` (`category`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 3. 自定义词典表
CREATE TABLE `custom_dictionary` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `feature_words` json NOT NULL,
  `version_records` json NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `custom_dictionary_user_idx` (`user_id`),
  CONSTRAINT `custom_dictionary_user_id_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 4. 转换记录表
CREATE TABLE `transfer_record` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `original_text` longtext NOT NULL,
  `transferred_text` longtext,
  `style_params` json NOT NULL,
  `multimodal_source` varchar(50) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `dictionary_id` bigint DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `transfer_record_user_idx` (`user_id`),
  KEY `transfer_record_created_at_idx` (`created_at`),
  KEY `transfer_record_dictionary_id_fk_custom_dictionary_id` (`dictionary_id`),
  CONSTRAINT `transfer_record_dictionary_id_fk_custom_dictionary_id` FOREIGN KEY (`dictionary_id`) REFERENCES `custom_dictionary` (`id`),
  CONSTRAINT `transfer_record_user_id_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 5. 系统日志表
CREATE TABLE `system_log` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `log_type` varchar(20) NOT NULL,
  `content` longtext NOT NULL,
  `metadata` json NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `user_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `system_log_log_type_idx` (`log_type`),
  KEY `system_log_created_at_idx` (`created_at`),
  KEY `system_log_user_id_fk_auth_user_id` (`user_id`),
  CONSTRAINT `system_log_user_id_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
*/
