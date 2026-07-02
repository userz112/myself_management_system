<template>
  <div class="avatar-wrapper" @click="$emit('click')">
    <el-avatar :size="size" class="user-avatar">
      <img v-if="src" :src="src" alt="avatar" @error="handleImgError" />
      <el-icon v-else><UserFilled /></el-icon>
    </el-avatar>
    <span v-if="username" class="username">{{ username }}</span>
    <el-icon v-if="showArrow" class="arrow"><ArrowDown /></el-icon>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import { UserFilled, ArrowDown } from '@element-plus/icons-vue'

const props = defineProps({
  size: {
    type: Number,
    default: 36
  },
  src: {
    type: String,
    default: ''
  },
  username: {
    type: String,
    default: ''
  },
  showArrow: {
    type: Boolean,
    default: true
  }
})

defineEmits(['click'])

const imgError = ref(false)

watch(() => props.src, () => {
  imgError.value = false
})

const handleImgError = () => {
  imgError.value = true
}
</script>

<style lang="scss" scoped>
.avatar-wrapper {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 6px 12px;
  border-radius: 24px;
  cursor: pointer;
  transition: background 0.3s;

  &:hover {
    background: rgba(255, 255, 255, 0.15);
  }

  .user-avatar {
    background: rgba(255, 255, 255, 0.2);
    color: #fff;
    flex-shrink: 0;

    img {
      width: 100%;
      height: 100%;
      object-fit: cover;
    }
  }

  .username {
    color: #fff;
    font-size: 14px;
  }

  .arrow {
    color: rgba(255, 255, 255, 0.7);
    font-size: 12px;
  }
}
</style>
