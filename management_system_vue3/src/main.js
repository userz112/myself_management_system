window.addEventListener('error', (e) => {
  if (e.message?.includes('ResizeObserver')) {
    e.stopImmediatePropagation()
  }
})

import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import store from './store'
import ElementPlus from 'element-plus'
import zhCn from 'element-plus/es/locale/lang/zh-cn'
import 'element-plus/dist/index.css'
import './assets/styles/reset.css'
import './assets/styles/border.css'

const app = createApp(App)

app.use(store)
   .use(router)
   .use(ElementPlus, { locale: zhCn })
   .mount('#app')
