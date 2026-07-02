<template>
  <main class="layout-main">
    <div class="main-card" v-if="activeTab === 'home'">
      <HomePage @menu-click="onMenuClick" />
    </div>
    <div class="main-card" v-else>
      <h3 class="tab-content-title">{{ activeTabName }}</h3>
      <p>{{ activeTabName }}页面内容</p>
    </div>
  </main>
</template>

<style lang="scss" scoped>
.layout-main {
  flex: 1;
  padding: 20px;
  background: #f0f2f5;

  .main-card {
    background: #fff;
    border-radius: 8px;
    padding: 24px;
    box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
    min-height: calc(100vh - 200px);
  }

  .tab-content-title {
    font-size: 18px;
    color: #333;
    margin-bottom: 16px;
  }
}
</style>

<script setup>
import { computed } from 'vue'
import { useStore } from 'vuex'
import HomePage from '@/views/index/index.vue'

const store = useStore()

const activeTab = computed(() => store.state.tabs.activeTab)

const activeTabName = computed(() => {
  const tab = store.state.tabs.openedTabs.find(t => t.id === activeTab.value)
  return tab ? tab.name : ''
})

const onMenuClick = (item) => {
  store.dispatch('tabs/addTab', item)
}
</script>
