# 后台管理系统 - 前端

基于 Vue 3 + Element Plus 的后台管理系统前端。

## 技术栈

- Vue 3
- Element Plus (UI 组件库)
- Vue Router (路由)
- Vuex (状态管理)
- Axios (HTTP 请求)

## 项目结构

```
src/
├── layout/          # 布局组件
│   ├── header/      # 顶栏（头像、面包屑）
│   └── footer/      # 底栏
├── components/      # 公共组件
├── assets/          # 静态资源（样式、图片、SVG 图标）
├── App.vue          # 根组件
└── main.js          # 入口文件
```

## 开发

```bash
# 安装依赖
npm install

# 启动开发服务器（默认 http://localhost:8080）
npm run serve

# 构建生产版本
npm run build
```

## 配置

Vue CLI 配置参考：[Configuration Reference](https://cli.vuejs.org/config/)
