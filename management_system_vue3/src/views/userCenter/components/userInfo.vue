<template>
  <div class="user-info-card">
    <el-descriptions :column="2" border>
      <el-descriptions-item>
        <template #label>
          <el-icon class="label-icon"><User /></el-icon>用户名
        </template>
        {{ info.username || '-' }}
      </el-descriptions-item>
      <el-descriptions-item>
        <template #label>
          <el-icon class="label-icon"><Avatar /></el-icon>角色
        </template>
        <el-tag size="small" type="primary">{{ info.role || '-' }}</el-tag>
      </el-descriptions-item>
      <el-descriptions-item>
        <template #label>
          <el-icon class="label-icon"><Message /></el-icon>邮箱
        </template>
        {{ info.email || '未设置' }}
      </el-descriptions-item>
      <el-descriptions-item>
        <template #label>
          <el-icon class="label-icon"><Phone /></el-icon>手机号
        </template>
        {{ info.phone || '未设置' }}
      </el-descriptions-item>
      <el-descriptions-item :span="2">
        <template #label>
          <el-icon class="label-icon"><Clock /></el-icon>注册时间
        </template>
        {{ info.create_time || '-' }}
      </el-descriptions-item>
    </el-descriptions>
  </div>
</template>

<script setup>
import { User, Avatar, Message, Phone, Clock } from '@element-plus/icons-vue'

defineProps({
  info: {
    type: Object,
    default: () => ({})
  }
})
</script>

<style lang="scss" scoped>
.user-info-card {
  :deep(.el-descriptions__label) {
    width: 100px;
    color: #888;
  }

  :deep(.el-descriptions__content) {
    color: #333;
    width: 300px;
  }
}

.label-icon {
  margin-right: 4px;
  vertical-align: middle;
  font-size: 14px;
}
</style>
