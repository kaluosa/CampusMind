<template>
  <el-container style="height: 100vh; align-items: center; justify-content: center;">
    <el-card class="login-card">
      <h2 style="text-align: center; margin-bottom: 20px;">CampusMind 登录</h2>
      <el-form :model="form" ref="formRef" label-position="top" style="width: 360px;">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="form.username" autocomplete="username" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="form.password" type="password" autocomplete="current-password" />
        </el-form-item>
        <el-button type="primary" style="width: 100%;" @click="submit">登录</el-button>
      </el-form>
    </el-card>
  </el-container>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { login } from '../../api/user'

const router = useRouter()
const form = reactive({ username: '', password: '' })
const formRef = ref(null)

const submit = async () => {
  if (!form.username || !form.password) {
    ElMessage.warning('请输入用户名和密码')
    return
  }
  try {
    const res = await login({ username: form.username, password: form.password })
    const data = res.data.data
    localStorage.setItem('token', data.token)
    localStorage.setItem('username', form.username)
    localStorage.setItem('role', data.role)
    localStorage.setItem('full_name', data.full_name)
    const redirect = data.role === 'admin' ? '/admin' : '/student'
    router.push(redirect)
  } catch (error) {
    console.error(error)
    ElMessage.error('登录失败，请检查用户名和密码')
  }
}
</script>

<style scoped>
.login-card {
  width: 420px;
}
</style>
