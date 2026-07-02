<template>
  <div class="layout-tabs">
    <div class="tabs-content">
      <el-tabs
        v-model="activeTab"
        type="card"
        class="tabs-component"
        @tab-click="handleTabClick"
        @tab-remove="handleTabRemove"
      >
        <el-tab-pane
          v-for="tab in openedTabs"
          :key="tab.id"
          :label="tab.name"
          :name="tab.id"
          :closable="tab.closable"
        >
          <template #label>
            <span class="tab-label">{{ tab.name }}</span>
          </template>
        </el-tab-pane>
      </el-tabs>
    </div>
  </div>
</template>

<style lang="scss" scoped>
.layout-tabs {
  background: #fff;
  border-bottom: 1px solid #e8e8e8;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.05);

  .tabs-content {
    padding: 0 16px;
  }

  .tabs-component {
    :deep(.el-tabs__header) {
      margin: 0;
      border-bottom: none;
    }

    :deep(.el-tabs__nav) {
      border: none;
    }

    :deep(.el-tabs__item) {
      height: 40px;
      line-height: 40px;
      font-size: 13px;
      color: #666;
      border: none;
      border-radius: 4px 4px 0 0;
      margin-right: 4px;
      padding: 0 16px !important;
      transition: all 0.2s;

      &:hover {
        color: #667eea;
        background: #f5f7fa;
      }

      &.is-active {
        color: #667eea;
        background: #f0f2ff;
      }
    }

    :deep(.el-tabs__item .el-icon-close) {
      font-size: 12px;
      margin-left: 6px;
      color: #999;
      transition: color 0.2s;

      &:hover {
        color: #333;
        background: #e0e0e0;
        border-radius: 50%;
      }
    }

    :deep(.el-tabs__content) {
      display: none;
    }
  }
}
</style>

<script setup>
import { computed, watch } from 'vue'
import { useStore } from 'vuex'
import { useRouter, useRoute } from 'vue-router'

const store = useStore()
const router = useRouter()
const route = useRoute()

const activeTab = computed({
  get: () => store.state.tabs.activeTab,
  set: (val) => {
    if (val) {
      store.dispatch('tabs/setActiveTab', val)
    }
  }
})

const openedTabs = computed(() => store.state.tabs.openedTabs)

const handleTabClick = (pane) => {
  router.push({ name: pane.paneName })
}

const handleTabRemove = (id) => {
  store.dispatch('tabs/removeTab', id)
}

watch(() => route.name, (name) => {
  if (name && name !== store.state.tabs.activeTab) {
    store.dispatch('tabs/setActiveTab', name)
  }
})
</script>
