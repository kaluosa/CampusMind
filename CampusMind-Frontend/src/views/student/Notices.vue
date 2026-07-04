<template>
  <el-card>
    <h2>通知中心</h2>
    <el-table :data="notices" style="width: 100%;" v-if="notices.length">
      <el-table-column prop="title" label="标题" />
      <el-table-column prop="content" label="内容" />
      <el-table-column prop="created_at" label="时间" />
      <el-table-column label="状态">
        <template #default="{ row }">
          <el-tag :type="row.is_read ? 'success' : 'warning'">
            {{ row.is_read ? '已读' : '未读' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button size="small" type="primary" @click="markRead(row.id)">标记为已读</el-button>
        </template>
      </el-table-column>
    </el-table>
    <div v-else style="text-align: center; color: #909399; padding: 40px 0;">暂无通知</div>
  </el-card>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { listMyNotices, markNoticeRead } from '../../api/notice'

const notices = ref([])

const loadNotices = async () => {
  const res = await listMyNotices({ offset: 0, limit: 20 })
  notices.value = res.data.data
}

const markRead = async id => {
  await markNoticeRead(id)
  await loadNotices()
}

onMounted(loadNotices)
</script>
