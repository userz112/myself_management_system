<template>
  <div class="page-container">
    <div class="page-header">
      <h3>用户管理</h3>
      <div class="header-right">
        <el-input
          v-model="searchKey"
          placeholder="搜索用户名"
          clearable
          style="width: 200px; margin-right: 10px"
          @keyup.enter="onSearch"
        />
        <el-button type="primary" @click="openAdd">新增用户</el-button>
      </div>
    </div>

    <el-card>
      <el-table :data="tableData" v-loading="loading">
        <el-table-column label="头像" width="70">
          <template #default="{ row }">
            <el-avatar :size="36" :src="avatarUrl(row.avatar)">
              <el-icon :size="18"><UserFilled /></el-icon>
            </el-avatar>
          </template>
        </el-table-column>
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="username" label="用户名" min-width="120" />
        <el-table-column prop="email" label="邮箱" min-width="160">
          <template #default="{ row }">
            {{ row.email || '-' }}
          </template>
        </el-table-column>
        <el-table-column prop="phone" label="手机号" width="130">
          <template #default="{ row }">
            {{ row.phone || '-' }}
          </template>
        </el-table-column>
        <el-table-column prop="role_id" label="角色" width="100">
          <template #default="{ row }">
            <el-tag :type="roleTagType(row.role_id)" size="small">
              {{ roleMap[row.role_id] || '-' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="create_date" label="创建时间" width="170">
          <template #default="{ row }">
            {{ row.create_date?.split('T')[0] || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="220">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="openEdit(row)">编辑</el-button>
            <el-button type="warning" link size="small" @click="openAvatar(row)">换头像</el-button>
            <el-button type="danger" link size="small" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <div class="pagination-wrap">
        <el-pagination
          v-model:current-page="page"
          v-model:page-size="pageSize"
          :page-sizes="[10, 20, 50]"
          :total="total"
          layout="total, sizes, prev, pager, next"
          background
          @current-change="fetchList"
          @size-change="onSizeChange"
        />
      </div>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="460px" @close="resetForm">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="form.username" maxlength="20" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="form.password" show-password maxlength="20" :placeholder="passwordPlaceholder" />
        </el-form-item>
        <el-form-item label="邮箱">
          <el-input v-model="form.email" />
        </el-form-item>
        <el-form-item label="手机号">
          <el-input v-model="form.phone" maxlength="11" />
        </el-form-item>
        <el-form-item label="角色" prop="role_id">
          <el-select v-model="form.role_id" style="width: 100%">
            <el-option
              v-for="(label, id) in roleMap"
              :key="id"
              :label="label"
              :value="Number(id)"
            />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="submitting" @click="submitForm">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="avatarVisible" title="更换头像" width="400px" @close="avatarFile = null">
      <div class="avatar-dialog">
        <el-avatar :size="80" :src="avatarPreview">
          <el-icon :size="40"><UserFilled /></el-icon>
        </el-avatar>
        <div class="avatar-actions">
          <el-button @click="triggerFile">选择图片</el-button>
          <span class="avatar-tip" v-if="!avatarFile">支持 jpg、png，大小不超过 2M</span>
          <span class="avatar-tip" v-else>{{ avatarFile.name }}</span>
          <input
            ref="avatarInput"
            type="file"
            accept="image/*"
            style="display: none"
            @change="onAvatarChange"
          />
        </div>
      </div>
      <template #footer>
        <el-button @click="avatarVisible = false">取消</el-button>
        <el-button type="primary" :loading="avatarUploading" :disabled="!avatarFile" @click="uploadAvatar">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { UserFilled } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/util/request'

const BASE_URL = 'http://localhost:8000'

const tableData = ref([])
const loading = ref(false)
const searchKey = ref('')
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)

const dialogVisible = ref(false)
const submitting = ref(false)
const formRef = ref(null)
const editId = ref(null)

const avatarVisible = ref(false)
const avatarUploading = ref(false)
const avatarFile = ref(null)
const avatarInput = ref(null)
const avatarTarget = ref({})

const roleMap = { 1: '超级管理员', 2: '管理员', 3: '成员' }
const roleTagType = (id) => ({ 1: 'danger', 2: 'warning', 3: '' }[id] || 'info')

const dialogTitle = computed(() => editId.value ? '编辑用户' : '新增用户')
const passwordPlaceholder = computed(() => editId.value ? '留空则不修改密码' : '留空则默认为 123456')

const avatarUrl = (src) => {
  if (!src) return ''
  if (src.startsWith('http')) return src
  if (src.startsWith('/media/')) return BASE_URL + src
  return BASE_URL + '/media/' + src
}

const avatarPreview = computed(() => {
  if (avatarFile.value) return URL.createObjectURL(avatarFile.value)
  return avatarUrl(avatarTarget.value.avatar)
})

const form = reactive({
  username: '',
  password: '',
  email: '',
  phone: '',
  role_id: 3
})

const rules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{
    validator: (_rule, value, callback) => {
      if (value && value.length < 6) {
        callback(new Error('密码长度不能少于6位'))
      } else {
        callback()
      }
    },
    trigger: 'blur'
  }],
  role_id: [{ required: true, message: '请选择角色', trigger: 'change' }]
}

const openAdd = () => {
  editId.value = null
  resetForm()
  dialogVisible.value = true
}

const openEdit = (row) => {
  editId.value = row.id
  form.username = row.username
  form.password = ''
  form.email = row.email || ''
  form.phone = row.phone || ''
  form.role_id = row.role_id
  dialogVisible.value = true
}

const resetForm = () => {
  formRef.value?.resetFields()
  form.password = ''
  form.email = ''
  form.phone = ''
  form.role_id = 3
}

const submitForm = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  submitting.value = true
  try {
    if (editId.value) {
      await request.put(`/user/userMenu/${editId.value}/`, {
        username: form.username,
        password: form.password || undefined,
        email: form.email || undefined,
        phone: form.phone || undefined,
        role_id: form.role_id
      })
      ElMessage.success('更新成功')
    } else {
      await request.post('/user/userMenu/', {
        username: form.username,
        password: form.password || undefined,
        email: form.email || undefined,
        phone: form.phone || undefined,
        role_id: form.role_id
      })
      ElMessage.success('添加成功')
    }
    dialogVisible.value = false
    fetchList()
  } catch (err) {
    // request 拦截器已提示
  } finally {
    submitting.value = false
  }
}

const openAvatar = (row) => {
  avatarTarget.value = row
  avatarFile.value = null
  avatarVisible.value = true
}

const triggerFile = () => {
  avatarInput.value.click()
}

const onAvatarChange = (e) => {
  const file = e.target.files[0]
  if (!file) return
  if (file.size > 2 * 1024 * 1024) {
    ElMessage.warning('头像大小不能超过2M')
    return
  }
  avatarFile.value = file
}

const uploadAvatar = async () => {
  if (!avatarFile.value) return
  avatarUploading.value = true
  const formData = new FormData()
  formData.append('avatar', avatarFile.value)
  try {
    const res = await request.post(`/user/userMenu/${avatarTarget.value.id}/`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    avatarTarget.value.avatar = res.data.avatar
    ElMessage.success('头像更新成功')
    avatarVisible.value = false
  } catch (err) {
    ElMessage.error(err.response?.data?.msg || '头像上传失败')
  } finally {
    avatarUploading.value = false
  }
}

const handleDelete = (row) => {
  ElMessageBox.confirm(`确定删除用户「${row.username}」吗？`, '提示', {
    type: 'warning'
  }).then(async () => {
    try {
      await request.delete(`/user/userMenu/${row.id}/`)
      ElMessage.success('删除成功')
      if (tableData.value.length === 1 && page.value > 1) {
        page.value--
      }
      fetchList()
    } catch (err) {
      // request 拦截器已提示
    }
  }).catch(() => {})
}

const onSearch = () => {
  page.value = 1
  fetchList()
}

const onSizeChange = () => {
  page.value = 1
  fetchList()
}

const fetchList = async () => {
  loading.value = true
  try {
    const res = await request.get('/user/userMenu/', {
      params: {
        page: page.value,
        page_size: pageSize.value,
        search_username: searchKey.value || undefined
      }
    })
    tableData.value = res.data.userMenu || []
    total.value = res.data.total || 0
  } catch (err) {
    ElMessage.error('获取用户列表失败')
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchList()
})
</script>

<style lang="scss" scoped>
.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;

  h3 { font-size: 18px; color: #333; margin: 0; }

  .header-right {
    display: flex;
    align-items: center;
  }
}

.pagination-wrap {
  display: flex;
  justify-content: flex-end;
  margin-top: 16px;
}

.avatar-dialog {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;

  .avatar-actions {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;

    .avatar-tip {
      font-size: 12px;
      color: #999;
    }
  }
}
</style>
