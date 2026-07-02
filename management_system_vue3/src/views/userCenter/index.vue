<template>
  <div class="user-center">
    <div class="uc-top">
      <Avatar
        :src="userInfo.avatar"
        :size="100"
        @update:src="onAvatarUpdate"
      />
      <div class="uc-greeting">
        <span class="uc-name">{{ userInfo.username || '--' }}</span>
        <span class="uc-role">
          <el-tag size="small" type="primary">{{ userInfo.role || '--' }}</el-tag>
        </span>
      </div>
    </div>

    <el-tabs v-model="activeTab">
      <el-tab-pane label="基本信息" name="info">
        <UserInfo :info="userInfo" @refresh="getUserInfo" />
      </el-tab-pane>
      <el-tab-pane label="修改密码" name="pwd">
        <ResetPwd />
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import request from '@/util/request'
import Avatar from './components/avatar.vue'
import UserInfo from './components/userInfo.vue'
import ResetPwd from './components/resetPwd.vue'

const userInfo = ref({})
const loading = ref(true)
const activeTab = ref('info')

const getUserInfo = async () => {
  try {
    const res = await request.get('/user/msg/')
    userInfo.value = res.data || {}
  } catch (error) {
    console.error('获取用户信息失败:', error)
  } finally {
    loading.value = false
  }
}

const onAvatarUpdate = (newSrc) => {
  userInfo.value.avatar = newSrc
}

onMounted(() => {
  getUserInfo()
})
</script>

<style lang="scss" scoped>
.user-center {
  .uc-top {
    display: flex;
    align-items: center;
    gap: 24px;
    padding: 24px;
    background: #fff;
    border-radius: 8px;
    margin-bottom: 20px;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.06);
  }

  .uc-greeting {
    display: flex;
    flex-direction: column;
    gap: 6px;
  }

  .uc-name {
    font-size: 20px;
    font-weight: 600;
    color: #333;
  }
}
</style>
