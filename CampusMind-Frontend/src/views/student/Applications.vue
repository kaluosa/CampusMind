<template>
  <el-card>
    <h2>我的申请</h2>
    <el-form :model="form" label-position="top" style="max-width: 600px; margin-bottom: 24px;">
      <el-form-item label="类型">
        <el-select v-model="form.transaction_type" placeholder="选择类型">
          <el-option label="请假" value="leave" />
          <el-option label="奖学金" value="scholarship" />
          <el-option label="借座" value="seat" />
        </el-select>
      </el-form-item>
      <el-form-item label="说明">
        <el-input type="textarea" v-model="form.details.reason" rows="4" />
      </el-form-item>
      <el-button type="primary" @click="handleSubmit">提交申请</el-button>
    </el-form>

    <el-table :data="applications" style="width: 100%;" v-if="applications.length">
      <el-table-column prop="transaction_type" label="类型" />
      <el-table-column prop="status" label="状态" />
      <el-table-column prop="created_at" label="提交时间" />
    </el-table>
  </el-card>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { submitApplication, getMyApplications } from '../../api/transaction'

const form = reactive({ transaction_type: 'leave', details: { reason: '' } })
const applications = ref([])

const loadApplications = async () => {
  try {
    const res = await getMyApplications({ offset: 0, limit: 20 })
    applications.value = res.data.data
  } catch (error) {
    console.error(error)
    ElMessage.error('加载申请列表失败')
  }
}

const handleSubmit = async () => {
  if (!form.details.reason) {
    ElMessage.warning('请填写申请说明')
    return
  }
  try {
    await submitApplication({ transaction_type: form.transaction_type, details: form.details })
    ElMessage.success('申请已提交')
    form.details.reason = ''
    await loadApplications()
  } catch (error) {
    console.error(error)
    ElMessage.error('申请提交失败，请稍后重试')
  }
}

onMounted(loadApplications)
</script>
