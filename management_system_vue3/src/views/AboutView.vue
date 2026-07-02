<template>
  <div class="about">
    <h1>This is an about page</h1>
    <el-button type="primary" @click="handleLogin">测试登录</el-button>
    <el-button type="success" @click="handleGetUserList">测试获取用户信息</el-button>
    
  </div>
</template>

<script setup>
import request from '@/util/request'

const handleLogin = async () => {
  const res = await request({
    url: '/user/jwt_test',
    method: 'get',
    params: {
      username: 'admin',
      password: 'admin123',
    },
  })
  console.log(res)
  if (res.code === '200') {
    let token = res.data.access
    console.log('登录成功','token='+token)
    localStorage.setItem('token',token)
  }else{
    console.log('登录失败')
  }
}
const handleGetUserList = async () => {
  const res = await request({
    url: '/user/test',
    method: 'get',
  })
  console.log(res)
  if (res.code === '200') {
    console.log('获取用户列表成功',res.data)
  }else{
    console.log('获取用户列表失败')
  }
}


</script>
