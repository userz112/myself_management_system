<template>
  <header class="layout-header">
    <div class="header-content">
      <div class="header-left">
        <div class="collapse-btn" @click="toggleMenu">
          <el-icon :size="18">
            <Expand v-if="menuCollapsed" />
            <Fold v-else />
          </el-icon>
        </div>
        <span class="logo">📊</span>
        <span class="title">后台管理系统</span>
        <Breadcrum :items="breadcrumbItems" />
      </div>
      <div class="header-right">
        <el-dropdown trigger="click" @command="handleCommand">
          <Avatar
            :src="avatarUrl"
            :username="username"
            @click="() => {}"
          />
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="userCenter">
                <el-icon><User /></el-icon>
                用户中心
              </el-dropdown-item>
              <el-dropdown-item command="logout" divided>
                <el-icon><SwitchButton /></el-icon>
                退出登录
              </el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>
    </div>
  </header>
</template>

<style lang="scss" scoped>
.layout-header {
  height: 60px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  position: sticky;
  top: 0;
  z-index: 100;

  .header-content {
    display: flex;
    justify-content: space-between;
    align-items: center;
    height: 100%;
    padding: 0 24px;
  }

  .header-left {
    display: flex;
    align-items: center;
    gap: 24px;

    .collapse-btn {
      width: 32px;
      height: 32px;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      color: #fff;
      border-radius: 6px;
      transition: background 0.2s;

      &:hover {
        background: rgba(255, 255, 255, 0.15);
      }
    }

    .logo {
      font-size: 28px;
    }

    .title {
      color: #fff;
      font-size: 20px;
      font-weight: 600;
      letter-spacing: 1px;
    }
  }
}
</style>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useStore } from 'vuex'
import { User, SwitchButton, Expand, Fold } from '@element-plus/icons-vue'
import { ElMessageBox } from 'element-plus'
import Avatar from './components/avatar.vue'
import Breadcrum from './components/breadcrum.vue'

const router = useRouter()
const route = useRoute()
const store = useStore()

const menuCollapsed = computed(() => store.state.menuCollapsed)

const toggleMenu = () => {
  store.dispatch('toggleMenu')
}

const BASE_URL = 'http://localhost:8000'

const avatarUrl = ref('')
const username = ref('')
const breadcrumbItems = ref([])

const initUserInfo = () => {
  username.value = localStorage.getItem('username') || '管理员'
  const avatar = localStorage.getItem('avatar')
  if (avatar) {
    avatarUrl.value = BASE_URL + avatar
  }
}

const generateBreadcrumb = () => {
  const items = [{ path: '/index', title: 'home' }]
  if (route.name && route.name !== 'home') {
    items.push({
      path: route.path,
      title: route.name
    })
  }
  breadcrumbItems.value = items
}

onMounted(() => {
  initUserInfo()
  generateBreadcrumb()
})

watch(() => route.path, () => {
  generateBreadcrumb()
})

const handleCommand = (command) => {
  if (command === 'userCenter') {
    store.dispatch('tabs/addTab', { id: '用户中心', name: '用户中心' })
    router.push({ name: '用户中心' })
  } else if (command === 'logout') {
    ElMessageBox.confirm('确定要退出登录吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning',
    }).then(() => {
      localStorage.removeItem('token')
      localStorage.removeItem('menu')
      localStorage.removeItem('username')
      localStorage.removeItem('avatar')
      router.push({ name: 'login' })
    }).catch(() => {})
  }
}
</script>
