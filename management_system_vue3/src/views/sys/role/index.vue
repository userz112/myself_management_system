<template>
  <div class="page-container">
    <div class="page-header">
      <h3>角色管理</h3>
    </div>

    <div class="role-cards">
      <div
        v-for="role in roles"
        :key="role.id"
        class="role-card"
        :class="{ active: activeRole?.id === role.id }"
        @click="selectRole(role)"
      >
        <div class="role-card-top">
          <span class="role-name">{{ role.name_display }}</span>
          <span class="role-count">{{ role.user_count }} 人</span>
        </div>
        <p class="role-desc">{{ role.description }}</p>
      </div>
    </div>

    <el-card v-if="activeRole" class="role-detail" v-loading="detailLoading">
      <el-tabs v-model="detailTab">
        <el-tab-pane label="菜单权限" name="menu">
          <div class="menu-toolbar">
            <el-button link size="small" @click="onCheckAllClick">全选</el-button>
            <el-button size="small" @click="resetMenu">重置</el-button>
            <el-button size="small" type="primary" @click="saveMenu" :loading="menuSaving">保存</el-button>
          </div>
          <el-tree
            ref="menuTreeRef"
            :data="menuTreeData"
            show-checkbox
            node-key="id"
            :default-checked-keys="activeRole.menu_ids"
            :props="{ children: 'children', label: 'name' }"
            default-expand-all
            check-strictly
            @check="onMenuCheck"
          />
          <el-empty v-if="!menuTreeData.length" description="暂无菜单数据" :image-size="60" />
        </el-tab-pane>
        <el-tab-pane label="用户列表" name="user">
          <el-table :data="roleUsers" v-loading="userLoading">
            <el-table-column label="头像" width="60">
              <template #default="{ row }">
                <el-avatar :size="30" :src="avatarUrl(row.avatar)">
                  <el-icon :size="16"><UserFilled /></el-icon>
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
            <el-table-column prop="create_date" label="注册时间" width="170">
              <template #default="{ row }">
                {{ row.create_date?.split('T')[0] || '-' }}
              </template>
            </el-table-column>
          </el-table>
          <el-empty v-if="!userLoading && !roleUsers.length" description="该角色暂无用户" :image-size="60" />
        </el-tab-pane>
      </el-tabs>
    </el-card>

    <el-empty v-else description="点击上方角色卡片查看详情" :image-size="60" />
  </div>
</template>

<script setup>
import { ref, computed, onMounted, nextTick } from 'vue'
import { useStore } from 'vuex'
import { UserFilled } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import request from '@/util/request'

const store = useStore()

const BASE_URL = 'http://localhost:8000'

const roles = ref([])
const activeRole = ref(null)
const detailTab = ref('menu')
const detailLoading = ref(false)
const userLoading = ref(false)
const menuSaving = ref(false)
const menuTreeRef = ref(null)
const menuTreeData = ref([])
const allMenuIds = computed(() => collectIds(menuTreeData.value))
const roleUsers = ref([])
const originMenuIds = ref([])

const avatarUrl = (src) => {
  if (!src) return ''
  if (src.startsWith('http')) return src
  if (src.startsWith('/media/')) return BASE_URL + src
  return BASE_URL + '/media/' + src
}

const fetchRoles = async () => {
  try {
    const res = await request.get('/role/list/')
    roles.value = (res.data?.roleList || []).map(r => ({
      ...r,
      menu_ids: []
    }))
    await fetchRoleMenus()
  } catch (err) {
    ElMessage.error('获取角色列表失败')
  }
}

const fetchMenuTree = async () => {
  try {
    const res = await request.get('/role/tree/')
    menuTreeData.value = res.data || []
  } catch (err) {
    ElMessage.error('获取菜单树失败')
  }
}

const fetchRoleMenus = async () => {
  try {
    const res = await request.get('/role/menu/')
    const list = res.data?.roleMenuList || []
    for (const role of roles.value) {
      role.menu_ids = list
        .filter(item => item.role_id === role.id)
        .map(item => item.menu_id)
    }
  } catch (err) {
    // ignore
  }
}

const selectRole = async (role) => {
  activeRole.value = role
  detailTab.value = 'menu'
  originMenuIds.value = [...role.menu_ids]
  await nextTick()
  menuTreeRef.value?.setCheckedKeys(role.menu_ids)
  fetchRoleUsers(role.id)
}

const onMenuCheck = (_node, checkedObj) => {
  if (!activeRole.value) return

  const { checkedKeys } = checkedObj
  let finalIds = [...checkedKeys]

  const findNodeAndChildren = (nodes, targetId) => {
    for (const node of nodes) {
      if (node.id === targetId) {
        const collectIds = (n) => {
          let ids = [n.id]
          if (n.children) {
            for (const child of n.children) {
              ids = ids.concat(collectIds(child))
            }
          }
          return ids
        }
        return collectIds(node)
      }
      if (node.children) {
        const found = findNodeAndChildren(node.children, targetId)
        if (found) return found
      }
    }
    return null
  }

  const prevIds = activeRole.value.menu_ids
  const removedIds = prevIds.filter(id => !checkedKeys.includes(id))

  for (const removedId of removedIds) {
    const childIds = findNodeAndChildren(menuTreeData.value, removedId)
    if (childIds) {
      finalIds = finalIds.filter(id => !childIds.includes(id))
    }
  }

  activeRole.value.menu_ids = finalIds
    nextTick(() => {
      menuTreeRef.value?.setCheckedKeys(finalIds)
    })
  }

const getAllNodes = (nodes, parentId = null) => {
  let result = []
  for (const node of nodes) {
    result.push({ ...node, parent_id: parentId })
    if (node.children) {
      result = result.concat(getAllNodes(node.children, node.id))
    }
  }
  return result
}

const onCheckAllClick = () => {
  if (!activeRole.value || !menuTreeRef.value) return
  const allIds = [...allMenuIds.value]
  const current = activeRole.value.menu_ids
  if (current.length === allIds.length) {
    activeRole.value.menu_ids = []
    menuTreeRef.value.setCheckedKeys([])
  } else {
    activeRole.value.menu_ids = allIds
    menuTreeRef.value.setCheckedKeys(allIds)
  }
}

const resetMenu = () => {
  activeRole.value.menu_ids = [...originMenuIds.value]
  menuTreeRef.value?.setCheckedKeys(originMenuIds.value)
}

const saveMenu = async () => {
  if (!activeRole.value) return
  menuSaving.value = true
  try {
    await request.post('/role/menu/', {
      role_id: activeRole.value.id,
      menu_ids: activeRole.value.menu_ids
    })
    originMenuIds.value = [...activeRole.value.menu_ids]
    // 更新 roles 中该角色的 menu_ids，方便下次点击
    const target = roles.value.find(r => r.id === activeRole.value.id)
    if (target) target.menu_ids = [...activeRole.value.menu_ids]
    // 如果修改的是当前登录用户的角色，刷新侧边栏菜单
    const myRoleId = localStorage.getItem('role_id')
    if (String(activeRole.value.id) === myRoleId) {
      store.dispatch('refreshMenu')
    }
    ElMessage.success('菜单权限保存成功')
  } catch (err) {
    ElMessage.error('保存失败')
  } finally {
    menuSaving.value = false
  }
}

const fetchRoleUsers = async (roleId) => {
  userLoading.value = true
  try {
    const res = await request.get('/role/users/', { params: { role_id: roleId } })
    roleUsers.value = res.data?.users || []
  } catch (err) {
    ElMessage.error('获取用户列表失败')
  } finally {
    userLoading.value = false
  }
}

const collectIds = (nodes) => {
  let ids = []
  for (const n of nodes) {
    ids.push(n.id)
    if (n.children) ids = ids.concat(collectIds(n.children))
  }
  return ids
}

onMounted(() => {
  fetchRoles()
  fetchMenuTree()
})
</script>

<style lang="scss" scoped>
.page-header {
  margin-bottom: 16px;

  h3 { font-size: 18px; color: #333; margin: 0; }
}

.role-cards {
  display: flex;
  gap: 16px;
  margin-bottom: 16px;
}

.role-card {
  flex: 1;
  background: #fff;
  border: 2px solid #eee;
  border-radius: 8px;
  padding: 18px 20px;
  cursor: pointer;
  transition: all 0.2s;

  &:hover {
    border-color: #c6d9ff;
  }

  &.active {
    border-color: #409eff;
    background: #f0f5ff;
  }

  .role-card-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 6px;

    .role-name {
      font-size: 15px;
      font-weight: 600;
      color: #333;
    }

    .role-count {
      font-size: 13px;
      color: #409eff;
      background: #ecf5ff;
      padding: 2px 10px;
      border-radius: 12px;
    }
  }

  .role-desc {
    margin: 0;
    font-size: 13px;
    color: #999;
  }
}

.role-detail {
  :deep(.el-card__body) {
    padding-top: 8px;
  }
}

.menu-toolbar {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
  padding-bottom: 12px;
  border-bottom: 1px solid #f0f0f0;
}
</style>
