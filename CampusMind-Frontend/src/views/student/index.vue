<template>
  <el-container style="height: 100vh;">
    <el-aside width="220px" style="background: #f5f7fa; padding: 20px;">
      <div style="padding: 0 0 20px 0; font-weight: 600;">学生空间</div>
      <el-menu default-active="info" @select="handleMenuSelect">
        <el-menu-item index="info">个人信息</el-menu-item>
        <el-menu-item index="kb">知识问答</el-menu-item>
        <el-menu-item index="applications">我的申请</el-menu-item>
        <el-menu-item index="notices">通知中心</el-menu-item>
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
import UserInfo from './UserInfo.vue'
import KnowledgeBase from './KnowledgeBase.vue'
import Applications from './Applications.vue'
import Notices from './Notices.vue'

const components = {
  UserInfo,
  KnowledgeBase,
  Applications,
  Notices,
}

const currentView = ref(components.UserInfo)

const handleMenuSelect = key => {
  const map = {
    info: 'UserInfo',
    kb: 'KnowledgeBase',
    applications: 'Applications',
    notices: 'Notices',
  }
  currentView.value = components[map[key]] || components.UserInfo
}

const logout = () => {
  localStorage.clear()
  window.location.href = '/login'
}
</script>
