<template>
  <div class="under-construction">
    <el-icon class="icon" :size="80">
      <Tools />
    </el-icon>
    <h2>页面正在建设中</h2>
    <p>该功能正在开发中，敬请期待...</p>
  </div>
</template>

<script setup>
import { Tools } from '@element-plus/icons-vue'
</script>

<style lang="scss" scoped>
.under-construction {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 60vh;
  color: #666;

  .icon {
    color: #e6a23c;
    margin-bottom: 24px;
  }

  h2 {
    margin: 0 0 12px;
    font-size: 24px;
    color: #333;
  }

  p {
    margin: 0;
    font-size: 14px;
    color: #999;
  }
}
</style>
