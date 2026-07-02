<template>
  <div class="layout-menu" :class="{ collapsed: menuCollapsed }">
    <div class="menu-home" :class="{ active: activeMenu === 'home' }" @click="goHome">
      <el-icon :size="20"><HomeFilled /></el-icon>
      <span v-show="!menuCollapsed" class="home-text">首页</span>
    </div>

    <div class="menu-list">
      <div
        v-for="item in menuList"
        :key="item.id"
        class="menu-group"
      >
        <div
          class="menu-parent"
          @click="toggleExpand(item.id)"
        >
          <span v-if="!menuCollapsed" class="menu-arrow">
            <el-icon v-if="openMenus[item.id]"><ArrowDown /></el-icon>
            <el-icon v-else><ArrowRight /></el-icon>
          </span>
          <span class="menu-icon">
            <el-icon><component :is="iconMap[item.icon || 'Folder']" /></el-icon>
          </span>
          <span v-show="!menuCollapsed" class="menu-text">{{ item.name }}</span>
        </div>
        <div
          v-show="openMenus[item.id] && !menuCollapsed"
          class="menu-children"
        >
          <div
            v-for="child in item.children"
            :key="child[1]"
            class="menu-item"
            :class="{ active: activeMenu === child[0] }"
            @click="handleMenuClick(child)"
          >
            <span class="menu-item-icon">
              <el-icon><component :is="iconMap[child[3] || 'Menu']" /></el-icon>
            </span>
            <span class="menu-text">{{ child[0] }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style lang="scss" scoped>
.layout-menu {
  width: 240px;
  min-height: 100vh;
  background: #fff;
  border-right: 1px solid #e8e8e8;
  box-shadow: 2px 0 8px rgba(0, 0, 0, 0.05);
  display: flex;
  flex-direction: column;
  transition: width 0.3s;
  flex-shrink: 0;

  &.collapsed {
    width: 64px;

    .menu-home {
      justify-content: center;
      padding: 16px 0;
      margin: 8px 4px;
    }

    .menu-parent {
      justify-content: center;
      padding: 10px 0;
    }
  }

  .menu-home {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 16px;
    margin: 8px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 8px;
    cursor: pointer;
    transition: all 0.3s;
    color: #fff;
    font-size: 15px;
    font-weight: 500;

    &:hover {
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
    }

    &.active {
      box-shadow: 0 4px 12px rgba(102, 126, 234, 0.6);
      transform: translateY(-2px);
    }

    .home-text {
      flex: 1;
    }
  }

  .menu-list {
    flex: 1;
    padding: 8px 0;
    overflow-y: auto;

    .menu-group {
      .menu-parent {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 10px 16px;
        cursor: pointer;
        transition: all 0.2s;
        color: #333;
        font-size: 14px;
        font-weight: 500;

        .menu-arrow {
          font-size: 12px;
          color: #999;
          width: 14px;
          display: flex;
          align-items: center;
        }

        .menu-icon {
          font-size: 16px;
          color: #667eea;
          display: flex;
          align-items: center;
        }

        &:hover {
          background: #f5f7fa;
        }
      }

      .menu-children {
        .menu-item {
          display: flex;
          align-items: center;
          gap: 8px;
          padding: 10px 16px 10px 56px;
          cursor: pointer;
          font-size: 13px;
          color: #666;
          transition: all 0.2s;

          .menu-item-icon {
            font-size: 14px;
            display: flex;
            align-items: center;
          }

          &:hover {
            background: #f5f7fa;
            color: #667eea;
          }

          &.active {
            color: #667eea;
            background: #f0f2ff;
            border-right: 3px solid #667eea;
          }
        }
      }
    }
  }
}
</style>

<script setup>
import { computed, ref, onMounted, watch, onUnmounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useStore } from 'vuex'
import {
  ArrowDown, ArrowRight, HomeFilled,
  Setting, Suitcase, User, Lock,
  Menu as MenuIcon, OfficeBuilding, Postcard,
  Folder
} from '@element-plus/icons-vue'
import * as ElementPlusIconsVue from '@element-plus/icons-vue'
import request from '@/util/request'

const router = useRouter()
const route = useRoute()
const store = useStore()

const menuCollapsed = computed(() => store.state.menuCollapsed)
const menuList = computed(() => store.state.menuList)

const iconMap = {
  Setting,
  Suitcase,
  User,
  Lock,
  Menu: MenuIcon,
  OfficeBuilding,
  Postcard,
  Folder,
  ...ElementPlusIconsVue
}

const openMenus = ref({})
const activeMenu = ref('home')

const handleMenuRefresh = () => {
  const roleId = localStorage.getItem('role_id')
  if (roleId) {
    request.get('/role/refresh/', { params: { role_id: roleId } })
      .then(res => {
        store.commit('SET_MENU', res.data)
        localStorage.setItem('menu', JSON.stringify(res.data))
      })
      .catch(() => {})
  }
}

onMounted(() => {
  menuList.value.forEach(item => {
    openMenus.value[item.id] = true
  })
  syncActiveMenu()
  window.addEventListener('menuRefresh', handleMenuRefresh)
})

onUnmounted(() => {
  window.removeEventListener('menuRefresh', handleMenuRefresh)
})

watch(() => store.state.menuList, (list) => {
  const newOpen = {}
  list.forEach(item => {
    newOpen[item.id] = openMenus.value[item.id] ?? true
  })
  openMenus.value = newOpen
})

watch(() => route.name, () => {
  syncActiveMenu()
})

const syncActiveMenu = () => {
  activeMenu.value = route.name || 'home'
}

const toggleExpand = (id) => {
  openMenus.value[id] = !openMenus.value[id]
}

const handleMenuClick = (child) => {
  const menuName = child[0]
  activeMenu.value = menuName

  const routeExists = router.getRoutes().some(route => route.name === menuName)

  if (routeExists) {
    store.dispatch('tabs/addTab', { id: menuName, name: menuName })
    router.push({ name: menuName })
  } else {
    store.dispatch('tabs/addTab', { id: 'UnderConstruction', name: '正在建设' })
    router.push({ name: 'UnderConstruction' })
  }
}

const goHome = () => {
  activeMenu.value = 'home'
  store.dispatch('tabs/setActiveTab', 'home')
  router.push({ name: 'home' })
}
</script>
