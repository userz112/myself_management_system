<template>
  <div class="avatar-box">
    <div class="avatar-wrap" @click="triggerUpload">
      <el-avatar :size="size" :src="fullSrc">
        <el-icon :size="size * 0.5"><UserFilled /></el-icon>
      </el-avatar>
      <div class="avatar-mask">
        <el-icon :size="18"><Camera /></el-icon>
        <span>更换头像</span>
      </div>
    </div>
    <input
      ref="fileInput"
      type="file"
      accept="image/*"
      style="display: none"
      @change="onFileChange"
    />
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { UserFilled, Camera } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import request from '@/util/request'

const props = defineProps({
  src: {
    type: String,
    default: ''
  },
  size: {
    type: Number,
    default: 100
  }
})

const emit = defineEmits(['update:src'])

const fileInput = ref(null)
const BASE_URL = 'http://localhost:8000'

const fullSrc = computed(() => {
  if (!props.src) return ''
  return props.src.startsWith('http') ? props.src : BASE_URL + props.src
})

const triggerUpload = () => {
  fileInput.value.click()
}

const onFileChange = async (e) => {
  const file = e.target.files[0]
  if (!file) return
  if (file.size > 2 * 1024 * 1024) {
    ElMessage.warning('头像大小不能超过2M')
    return
  }
  const formData = new FormData()
  formData.append('avatar', file)
  try {
    const res = await request.post('/user/avatar/', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    if (res.data.avatar) {
      emit('update:src', res.data.avatar)
      ElMessage.success('头像更新成功')
    }
  } catch (err) {
    ElMessage.error(err.response?.data?.msg || '头像上传失败')
  }
}
</script>

<style lang="scss" scoped>
.avatar-box {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.avatar-wrap {
  position: relative;
  cursor: pointer;
  border-radius: 50%;

  .avatar-mask {
    position: absolute;
    inset: 0;
    border-radius: 50%;
    background: rgba(0, 0, 0, 0.4);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    color: #fff;
    font-size: 12px;
    gap: 4px;
    opacity: 0;
    transition: opacity 0.3s;
  }

  &:hover .avatar-mask {
    opacity: 1;
  }
}
</style>
