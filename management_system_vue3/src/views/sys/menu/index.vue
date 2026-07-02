<template>
  <div class="page-container">
    <div class="page-header">
      <h3>菜单管理</h3>
      <el-button type="primary" @click="openAdd">新增菜单</el-button>
    </div>

    <el-card>
      <el-table :data="treeData" row-key="id" default-expand-all :tree-props="{ children: 'children' }" v-loading="loading">
        <el-table-column prop="name" label="菜单名称" min-width="200" />
        <el-table-column prop="menu_type_display" label="类型" width="100">
          <template #default="{ row }">
            <el-tag :type="menuTypeTag(row.menu_type)" size="small">{{ row.menu_type_display }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="url" label="路由地址" min-width="180">
          <template #default="{ row }">
            {{ row.url || '-' }}
          </template>
        </el-table-column>
        <el-table-column prop="icon" label="图标" width="100">
          <template #default="{ row }">
            <el-icon v-if="row.icon && iconMap[row.icon]"><component :is="iconMap[row.icon]" /></el-icon>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="sort" label="排序" width="80" />
        <el-table-column prop="update_time" label="更新时间" width="170" />
        <el-table-column label="操作" width="220">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="openEdit(row)">编辑</el-button>
            <el-button
              type="danger"
              link
              size="small"
              :disabled="isProtected(row.name)"
              @click="handleDelete(row)"
            >
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="500px" @close="resetForm">
      <el-form ref="formRef" :model="form" :rules="rules" label-width="100px">
        <el-form-item label="菜单名称" prop="name">
          <el-input v-model="form.name" maxlength="20" />
        </el-form-item>
        <el-form-item label="菜单类型" prop="menu_type">
          <el-select v-model="form.menu_type" style="width: 100%">
            <el-option label="目录" :value="1" />
            <el-option label="菜单" :value="2" />
          </el-select>
        </el-form-item>
        <el-form-item label="上级菜单">
          <el-tree-select
            v-model="form.parent_id"
            :data="menuOptions"
            :check-strictly="true"
            :clearable="true"
            placeholder="请选择"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="路由地址">
          <el-input v-model="form.url" placeholder="例如：/new-page" />
        </el-form-item>
        <el-form-item label="图标">
          <el-select v-model="form.icon" placeholder="选择图标" clearable filterable style="width: 100%">
            <el-option
              v-for="icon in iconList"
              :key="icon"
              :label="icon"
              :value="icon"
            >
              <div class="icon-option">
                <el-icon><component :is="iconMap[icon]" /></el-icon>
                <span>{{ icon }}</span>
              </div>
            </el-option>
          </el-select>
        </el-form-item>
        <el-form-item label="排序">
          <el-input-number v-model="form.sort" :min="0" style="width: 100%" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" :loading="submitting" @click="submitForm">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, watch } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import * as ElementPlusIconsVue from '@element-plus/icons-vue'
import request from '@/util/request'

const iconMap = ElementPlusIconsVue
const iconList = Object.keys(iconMap).filter(key => typeof iconMap[key] === 'object' && iconMap[key] !== null)

const loading = ref(false)
const menuList = ref([])
const dialogVisible = ref(false)
const submitting = ref(false)
const formRef = ref(null)
const editId = ref(null)

const protectedNames = ['系统管理', '角色管理', '用户管理', '菜单管理']

const dialogTitle = computed(() => editId.value ? '编辑菜单' : '新增菜单')

const form = reactive({
  name: '',
  menu_type: 2,
  parent_id: null,
  url: '',
  icon: '',
  sort: 0
})

const rules = {
  name: [{ required: true, message: '请输入菜单名称', trigger: 'blur' }],
  menu_type: [{ required: true, message: '请选择菜单类型', trigger: 'change' }]
}

// 构建树形数据
const buildTree = (list, parentId = null) => {
  return list
    .filter(item => item.parent_id === parentId)
    .sort((a, b) => a.sort - b.sort)
    .map(item => ({
      ...item,
      children: buildTree(list, item.id)
    }))
}

const treeData = computed(() => buildTree(menuList.value))

// 构建选择器选项（目录只能选择目录作为父级）
const buildOptions = (list, parentId = null, level = 0) => {
  const filtered = list.filter(item => {
    if (item.parent_id !== parentId) return false
    if (form.menu_type === 1) {
      return item.menu_type === 1
    }
    return true
  })

  const sorted = filtered.sort((a, b) => a.sort - b.sort)
  const result = []

  for (const item of sorted) {
    const option = {
      value: item.id,
      label: '　'.repeat(level) + item.name
    }

    const children = buildOptions(list, item.id, level + 1)
    if (children.length > 0) {
      option.children = children
    }

    result.push(option)
  }

  return result
}

const menuOptions = computed(() => buildOptions(menuList.value))

// 监听菜单类型变化，目录只能做一级菜单
watch(() => form.menu_type, () => {
  form.parent_id = null
})

const menuTypeTag = (type) => {
  const map = { 1: '', 2: 'primary' }
  return map[type] || 'info'
}

const isProtected = (name) => protectedNames.includes(name)

const openAdd = () => {
  editId.value = null
  resetForm()
  dialogVisible.value = true
}

const openEdit = (row) => {
  editId.value = row.id
  form.name = row.name
  form.menu_type = row.menu_type
  form.parent_id = row.menu_type === 1 ? null : row.parent_id
  form.url = row.url
  form.icon = row.icon
  form.sort = row.sort
  dialogVisible.value = true
}

const resetForm = () => {
  formRef.value?.resetFields()
  form.name = ''
  form.menu_type = 2
  form.parent_id = null
  form.url = ''
  form.icon = ''
  form.sort = 0
}

const submitForm = async () => {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return
  submitting.value = true
  try {
    const submitData = { ...form }

    if (!editId.value && !form.url && form.menu_type === 2) {
      submitData.url = `/menu-${Date.now()}`
    }

    if (editId.value) {
      await request.post('/menu/update/', {
        id: editId.value,
        ...submitData
      })
      ElMessage.success('更新成功')
    } else {
      await request.post('/menu/create/', submitData)
      ElMessage.success('添加成功')
    }
    dialogVisible.value = false
    await fetchList()
    refreshSidebarMenu()
  } catch (err) {
    // request 拦截器已提示
  } finally {
    submitting.value = false
  }
}

const refreshSidebarMenu = () => {
  const roleId = localStorage.getItem('role_id')
  if (roleId) {
    request.get('/role/refresh/', { params: { role_id: roleId } })
      .then(res => {
        const menuData = res.data
        localStorage.setItem('menuData', JSON.stringify(menuData))
        window.dispatchEvent(new Event('menuRefresh'))
      })
      .catch(() => {})
  }
}

const handleDelete = (row) => {
  ElMessageBox.confirm(`确定删除菜单「${row.name}」吗？`, '提示', {
    type: 'warning'
  }).then(async () => {
    try {
      await request.post('/menu/delete/', { id: row.id })
      ElMessage.success('删除成功')
      await fetchList()
      refreshSidebarMenu()
    } catch (err) {
      // request 拦截器已提示
    }
  }).catch(() => {})
}

const fetchList = async () => {
  loading.value = true
  try {
    const res = await request.get('/menu/list/')
    menuList.value = res.data.menuList || []
  } catch (err) {
    ElMessage.error('获取菜单列表失败')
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

  h3 {
    font-size: 18px;
    color: #333;
    margin: 0;
  }
}

.icon-option {
  display: flex;
  align-items: center;
  gap: 8px;
}
</style>
