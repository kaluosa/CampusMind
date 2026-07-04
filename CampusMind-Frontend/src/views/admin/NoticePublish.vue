<template>
  <el-card>
    <h2>发布通知</h2>
    <el-form :model="form" label-position="top" style="max-width: 600px;">
      <el-form-item label="标题"><el-input v-model="form.title" /></el-form-item>
      <el-form-item label="内容"><el-input type="textarea" v-model="form.content" rows="4" /></el-form-item>
      <el-button type="primary" @click="publish">发布</el-button>
    </el-form>
  </el-card>
</template>

<script setup>
import { reactive } from 'vue'
import { ElMessage } from 'element-plus'
import { publishNotice } from '../../api/notice'

const form = reactive({ title: '', content: '' })

const publish = async () => {
  if (!form.title || !form.content) {
    ElMessage.warning('请填写标题和内容')
    return
  }
  try {
    await publishNotice({ title: form.title, content: form.content })
    ElMessage.success('公告发布成功')
    form.title = ''
    form.content = ''
  } catch (error) {
    console.error(error)
    ElMessage.error('公告发布失败')
  }
}
</script>
