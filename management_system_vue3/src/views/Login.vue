<template>
  <div class="login-container">
    <div class="login-box">
      <div class="login-header">
        <el-icon class="login-icon" :size="60"><UserFilled /></el-icon>
        <h2 class="login-title">后台管理系统</h2>
      </div>
      <el-form :model="loginForm" :rules="loginRules" ref="loginFormRef" class="login-form">
        <el-form-item prop="username">
          <el-input
            v-model="loginForm.username"
            placeholder="请输入用户名"
            size="large"
          >
            <template #prefix>
              <el-icon><User /></el-icon>
            </template>
          </el-input>
        </el-form-item>
        <el-form-item prop="password">
          <el-input
            v-model="loginForm.password"
            type="password"
            placeholder="请输入密码"
            size="large"
            show-password
            @keyup.enter="handleLogin"
          >
            <template #prefix>
              <el-icon><Lock /></el-icon>
            </template>
          </el-input>
        </el-form-item>
        <el-form-item>
          <div class="login-options">
            <el-checkbox v-model="rememberMe">
              <el-icon><Check /></el-icon>
              记住密码
            </el-checkbox>
            <el-link type="primary" underline="never">
              <el-icon><Key /></el-icon>
              忘记密码？
            </el-link>
          </div>
        </el-form-item>
        <el-form-item>
          <el-button
            type="primary"
            size="large"
            :loading="loading"
            @click="handleLogin"
            class="login-btn"
          >
            <el-icon v-if="!loading"><Right /></el-icon>
            登 录
          </el-button>
        </el-form-item>
      </el-form>
      <div class="login-footer">
        <el-divider>其他登录方式</el-divider>
        <div class="social-login">
          <el-button circle size="large">
            <el-icon><ChatDotRound /></el-icon>
          </el-button>
          <el-button circle size="large">
            <el-icon><Phone /></el-icon>
          </el-button>
          <el-button circle size="large">
            <el-icon><Message /></el-icon>
          </el-button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
  import { ref, reactive } from 'vue'
  import { User, Lock, Right, UserFilled, Check, Key, ChatDotRound, Phone, Message } from '@element-plus/icons-vue'
  import request from '@/util/request'
  import router from '@/router'
  import { useStore } from 'vuex'

  const loginFormRef = ref(null)
  const loading = ref(false)
  const rememberMe = ref(false)
  const store = useStore()

  const loginForm = reactive({
    username: '',
    password: '',
  })

  const loginRules = {
    username: [
      { required: true, message: '请输入用户名', trigger: 'blur' }
    ],
    password: [
      { required: true, message: '请输入密码', trigger: 'blur' },
      { min: 6, message: '密码长度不能小于6位', trigger: 'blur' }
    ]
  }

  const handleLogin = async () => {
    await loginFormRef.value.validate(async (valid) => {
      if (valid) {
        try{
          let loginRes = await request({
            url: '/user/login/',
            method: 'post',
            data: loginForm
          })
          console.log(loginRes)
          localStorage.setItem('token', loginRes.data.refresh)
          localStorage.setItem('username', loginRes.data.username || '')
          localStorage.setItem('avatar', loginRes.data.avatar || '')
          localStorage.setItem('role_id', loginRes.data.role_id || '')
          store.commit('SET_MENU', loginRes.menu)
          let token = localStorage.getItem('token')
          if (rememberMe.value) {
            localStorage.setItem('remember_username', loginForm.username)
            localStorage.setItem('remember_password', btoa(loginForm.password))
          } else {
            localStorage.removeItem('remember_username')
            localStorage.removeItem('remember_password')
          }
          router.push({ name: 'home'})
        } catch (error) {
          console.log(error)
        }
      } else {
        console.log('登录失败')
      }
    })
  }
  const savedUsername = localStorage.getItem('remember_username')
  const savedPassword = localStorage.getItem('remember_password')
  if (savedUsername && savedPassword) {
    loginForm.username = savedUsername
    loginForm.password = atob(savedPassword)
    rememberMe.value = true
  }


</script>

<style scoped>
.login-container {
  width: 100%;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background-image: url('@/assets/image/image.png');
  background-size: cover;
}

.login-box {
  width: 400px;
  padding: 40px;
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
}

.login-header {
  text-align: center;
  margin-bottom: 30px;
}

.login-icon {
  color: #409eff;
  margin-bottom: 10px;
}

.login-title {
  color: #333;
  font-size: 24px;
}

.login-options {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
}

.login-btn {
  width: 100%;
}

.login-footer {
  margin-top: 20px;
}

.social-login {
  display: flex;
  justify-content: center;
  gap: 20px;
}
</style>
