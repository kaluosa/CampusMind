<template>
  <el-card>
    <h2>审批管理</h2>
    <el-table :data="applications" style="width: 100%;" v-if="applications.length">
      <el-table-column prop="applicant_username" label="用户名" />
      <el-table-column prop="applicant_full_name" label="姓名" />
      <el-table-column prop="transaction_type" label="类型" />
      <el-table-column prop="status" label="状态" />
      <el-table-column prop="created_at" label="提交时间" />
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button size="small" type="success" @click="openApprove(row, 'approved')">通过</el-button>
          <el-button size="small" type="danger" @click="openApprove(row, 'rejected')">拒绝</el-button>
        </template>
      </el-table-column>
    </el-table>
    <div v-else style="text-align: center; color: #909399; padding: 40px 0;">暂无待审批申请</div>

    <el-dialog title="审批意见" :visible.sync="dialogVisible">
      <el-form :model="approvalForm" label-position="top">
        <el-form-item label="申请人">
          <span>{{ selectedApplication?.applicant_username }}</span>
        </el-form-item>
        <el-form-item label="结果">
          <span>{{ approvalForm.status === 'approved' ? '通过' : '拒绝' }}</span>
        </el-form-item>
        <el-form-item label="审批意见">
          <el-input type="textarea" v-model="approvalForm.opinion" rows="4" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitApproval">提交</el-button>
      </template>
    </el-dialog>
  </el-card>
</template>

<script setup>
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import { listApplications, approveApplication } from '../../api/transaction'

const applications = ref([])
const dialogVisible = ref(false)
const selectedApplication = ref(null)
const approvalForm = ref({ status: 'approved', opinion: '' })

const loadApplications = async () => {
  try {
    const res = await listApplications({ offset: 0, limit: 50 })
    applications.value = res.data.data
  } catch (error) {
    console.error(error)
    ElMessage.error('加载申请列表失败')
  }
}

const openApprove = (row, status) => {
  selectedApplication.value = row
  approvalForm.value = { status, opinion: '' }
  dialogVisible.value = true
}

const submitApproval = async () => {
  if (!selectedApplication.value) {
    return
  }
  try {
    await approveApplication(selectedApplication.value.id, {
      status: approvalForm.value.status,
      opinion: approvalForm.value.opinion,
    })
    ElMessage.success('审批已提交')
    dialogVisible.value = false
    await loadApplications()
  } catch (error) {
    console.error(error)
    ElMessage.error('审批提交失败')
  }
}

loadApplications()
</script>
