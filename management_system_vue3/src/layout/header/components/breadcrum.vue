<template>
  <div class="breadcrumb-wrapper" v-if="items.length">
    <el-breadcrumb separator="/">
      <el-breadcrumb-item
        v-for="item in items"
        :key="item.path"
        :to="item.path ? { path: item.path } : undefined"
      >
        {{ item.title === 'home' ? '首页' : item.title }}
      </el-breadcrumb-item>
    </el-breadcrumb>
  </div>
</template>

<script setup>
defineProps({
  items: {
    type: Array,
    default: () => []
  }
})
</script>

<style lang="scss" scoped>
.breadcrumb-wrapper {
  padding: 4px 0;

  :deep(.el-breadcrumb__inner) {
    color: rgba(255, 255, 255, 0.8);
    font-weight: 400;
    transition: color 0.3s;

    &:hover {
      color: #fff;
    }
  }

  :deep(.el-breadcrumb__separator) {
    color: rgba(255, 255, 255, 0.5);
  }

  :deep(.el-breadcrumb__item:last-child .el-breadcrumb__inner) {
    color: #fff;
    font-weight: 500;
    cursor: default;

    &:hover {
      color: #fff;
    }
  }
}
</style>
