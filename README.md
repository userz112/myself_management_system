# 后台管理系统

基于 **Django 6.0 + Vue 3 + Element Plus** 的通用后台管理系统，支持用户、角色、菜单的 RBAC 权限管理。

## 功能特性

- 🔐 **用户认证** — JWT 登录认证，自定义中间件校验
- 👤 **用户管理** — 用户 CRUD、头像上传、角色分配
- 🎭 **角色管理** — 超级管理员 / 管理员 / 成员三级角色，支持菜单权限分配
- 📋 **菜单管理** — 目录 / 菜单 / 按钮三级类型，支持树形结构、排序、图标
- 🎨 **Element Plus** — 美观的 UI 组件库
- 🌐 **跨域支持** — Django CORS Headers 已配置

## 技术栈

| 层级 | 技术 |
|------|------|
| 后端框架 | Django 6.0 |
| API | Django REST Framework |
| 认证 | Simple JWT |
| 数据库 | MySQL |
| 前端框架 | Vue 3 |
| UI 组件 | Element Plus |
| 状态管理 | Vuex |
| 路由 | Vue Router |
| HTTP 客户端 | Axios |

## 项目结构

```
├── management_system/          # Django 后端
│   ├── management_system/      # 项目配置 (settings, urls, wsgi)
│   ├── user/                   # 用户模块
│   ├── role/                   # 角色权限模块
│   └── menu/                   # 菜单模块
├── management_system_vue3/     # Vue3 前端
│   ├── src/
│   │   ├── layout/             # 布局组件 (header, footer)
│   │   ├── components/         # 公共组件
│   │   └── assets/             # 静态资源
│   └── public/                 # 入口 HTML
├── .env.example                # 环境变量模板
└── README.md
```

## 快速开始

### 环境要求

- Python 3.10+
- Node.js 18+
- MySQL 5.7+

### 后端配置

```bash
# 1. 进入后端目录
cd management_system

# 2. 创建虚拟环境
python -m venv venv
source venv/bin/activate   # Linux/Mac
# venv\Scripts\activate    # Windows

# 3. 安装依赖
pip install django djangorestframework django-cors-headers djangorestframework-simplejwt mysqlclient

# 4. 配置环境变量（复制 .env.example 为 .env 并修改）
cp ../.env.example .env

# 5. 创建数据库（MySQL 中执行）
# CREATE DATABASE db_admin3 DEFAULT CHARACTER SET utf8mb4;

# 6. 执行迁移
python manage.py migrate

# 7. 启动服务
python manage.py runserver
```

### 前端配置

```bash
# 1. 进入前端目录
cd management_system_vue3

# 2. 安装依赖
npm install

# 3. 启动开发服务器
npm run serve

# 4. 构建生产环境
npm run build
```

### 访问地址

- 后端 API：http://localhost:8000
- 前端页面：http://localhost:8080

## 环境变量

参考 `.env.example` 文件：

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `DJANGO_SECRET_KEY` | Django 密钥 | - |
| `DJANGO_DB_NAME` | 数据库名 | `db_admin3` |
| `DJANGO_DB_USER` | 数据库用户 | `root` |
| `DJANGO_DB_PASSWORD` | 数据库密码 | - |
| `DJANGO_DB_HOST` | 数据库主机 | `localhost` |
| `DJANGO_DB_PORT` | 数据库端口 | `3306` |

## License

MIT
