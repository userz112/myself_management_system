<template>
  <div class="layout">
    <div class="layout-body">
      <Menu />
      <div class="layout-right">
        <Header />
        <Tabs />
        <main class="layout-main">
          <router-view />
        </main>
        <Footer />
      </div>
    </div>
  </div>
</template>

<style lang="scss" scoped>
.layout {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
  background-color: #f0f2f5;
}

.layout-body {
  display: flex;
  flex: 1;
}

.layout-right {
  display: flex;
  flex-direction: column;
  flex: 1;
  min-width: 0;
}

.layout-main {
  flex: 1;
  padding: 20px;
}
</style>

<script setup>
import Header from '@/layout/header/index.vue'
import Footer from '@/layout/footer/index.vue'
import Tabs from '@/layout/tabs/index.vue'
import Menu from '@/layout/menu/index.vue'
</script>
