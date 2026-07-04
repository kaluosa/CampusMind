<template>
  <el-container style="height: 100vh;">
    <el-aside width="220px" style="background: #f5f7fa; padding: 20px;">
      <div style="padding: 0 0 20px 0; font-weight: 600;">管理员</div>
      <el-menu default-active="account" @select="handleMenuSelect">
        <el-menu-item index="account">账号管理</el-menu-item>
        <el-menu-item index="approval">审批管理</el-menu-item>
        <el-menu-item index="knowledge">知识库管理</el-menu-item>
        <el-menu-item index="notice">公告发布</el-menu-item>
        <el-menu-item index="statistics">统计分析</el-menu-item>
      </el-menu>
      <el-button type="text" @click="logout" style="margin-top: 24px;">退出登录</el-button>
    </el-aside>
    <el-main style="padding: 24px;">
      <component :is="currentView" />
    </el-main>
  </el-container>
</template>

<script setup>
import { ref } from 'vue'
import AccountManage from './AccountManage.vue'
import NoticePublish from './NoticePublish.vue'
import Statistics from './Statistics.vue'
import ApprovalManage from './ApprovalManage.vue'
import KnowledgeBaseManage from './KnowledgeBaseManage.vue'

const components = {
  AccountManage,
  NoticePublish,
  Statistics,
  ApprovalManage,
  KnowledgeBaseManage,
}

const currentView = ref(components.AccountManage)

const handleMenuSelect = key => {
  const map = {
    account: 'AccountManage',
    approval: 'ApprovalManage',
    knowledge: 'KnowledgeBaseManage',
    notice: 'NoticePublish',
    statistics: 'Statistics',
  }
  currentView.value = components[map[key]] || components.AccountManage
}

const logout = () => {
  localStorage.clear()
  window.location.href = '/login'
}
</script>
