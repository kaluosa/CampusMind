<template>
  <el-container style="padding: 24px;">
    <el-card>
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
        <h2>账号管理</h2>
      </div>
      <el-form :model="form" label-position="top" style="max-width: 600px; margin-bottom: 24px;">
        <el-form-item label="用户名"><el-input v-model="form.username" /></el-form-item>
        <el-form-item label="姓名"><el-input v-model="form.full_name" /></el-form-item>
        <el-form-item label="角色"><el-select v-model="form.role"><el-option label="学生" value="student" /><el-option label="管理员" value="admin" /></el-select></el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleCreateUser">新增账号</el-button>
        </el-form-item>
      </el-form>
      <el-table :data="users" style="width: 100%">
        <el-table-column prop="username" label="用户名" />
        <el-table-column prop="full_name" label="姓名" />
        <el-table-column prop="role" label="角色" />
        <el-table-column prop="college" label="学院" />
        <el-table-column prop="class_name" label="班级" />
        <el-table-column prop="major" label="专业" />
        <el-table-column label="操作">
          <template #default="{ row }">
            <el-button type="warning" size="small" @click="handleResetPassword(row.username)">重置密码</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </el-container>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { createUser, listUsers, resetPassword } from '../../api/user'
import { ElMessage } from 'element-plus'

const form = reactive({ username: '', full_name: '', role: 'student' })
const users = ref([])

const loadUsers = async () => {
  try {
    const res = await listUsers({ offset: 0, limit: 50 })
    users.value = res.data.data
  } catch (error) {
    console.error(error)
    ElMessage.error('加载用户列表失败')
  }
}

const handleCreateUser = async () => {
  if (!form.username || !form.full_name) {
    ElMessage.warning('请输入用户名和姓名')
    return
  }
  try {
    await createUser({ ...form })
    ElMessage.success('账号已创建')
    form.username = ''
    form.full_name = ''
    form.role = 'student'
    await loadUsers()
  } catch (error) {
    console.error(error)
    ElMessage.error('新增账号失败，请检查输入内容')
  }
}

const handleResetPassword = async username => {
  try {
    await resetPassword({ username })
    ElMessage.success('密码已重置为 123456')
  } catch (error) {
    console.error(error)
    ElMessage.error('重置密码失败')
  }
}

onMounted(loadUsers)
</script>
