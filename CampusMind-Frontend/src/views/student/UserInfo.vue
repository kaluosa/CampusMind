<template>
  <el-container style="padding: 24px;">
    <el-card>
      <h2>我的信息</h2>
      <el-form label-position="top" style="max-width: 600px;">
        <el-form-item label="用户名"><span>{{ profile.username }}</span></el-form-item>
        <el-form-item label="姓名"><span>{{ profile.full_name }}</span></el-form-item>
        <el-form-item label="学院"><span>{{ profile.college }}</span></el-form-item>
        <el-form-item label="班级"><span>{{ profile.class_name }}</span></el-form-item>
        <el-form-item label="专业"><span>{{ profile.major }}</span></el-form-item>
      </el-form>
    </el-card>
  </el-container>
</template>

<script setup>
import { reactive, onMounted } from 'vue'
import { getProfile } from '../../api/user'

const profile = reactive({ username: '', full_name: '', college: '', class_name: '', major: '' })

const loadProfile = async () => {
  const res = await getProfile()
  Object.assign(profile, res.data.data)
}

onMounted(loadProfile)
</script>
