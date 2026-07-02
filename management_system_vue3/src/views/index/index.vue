<template>
  <div class="home-page">
    <div class="welcome">
      <p>欢迎 <strong>{{ username }}</strong> 使用后台管理系统</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const username = ref('管理员')

onMounted(() => {
  const saved = localStorage.getItem('username')
  if (saved) username.value = saved
})
</script>

<style lang="scss" scoped>
.home-page {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 60vh;
}

.welcome {
  text-align: center;

  p {
    font-size: 18px;
    color: #555;
    margin: 0;

    strong {
      color: #409eff;
      font-weight: 600;
    }
  }
}
</style>
