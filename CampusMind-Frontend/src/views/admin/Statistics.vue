<template>
  <el-card>
    <h2>统计分析</h2>
    <div class="stat-grid">
      <el-card class="stat-item" v-for="(value, key) in summary" :key="key">
        <div class="stat-title">{{ key }}</div>
        <div class="stat-value">{{ value }}</div>
      </el-card>
    </div>
    <div style="margin-top: 24px;">
      <h3>申请类型占比</h3>
      <div ref="pieChart" class="chart" />
    </div>
  </el-card>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue'
import * as echarts from 'echarts'
import { fetchOverview } from '../../api/statistics'

const summary = reactive({})
const pieChart = ref(null)
let chartInstance

const initChart = data => {
  if (!pieChart.value) return
  chartInstance = echarts.init(pieChart.value)
  chartInstance.setOption({
    tooltip: { trigger: 'item' },
    legend: { top: 'bottom' },
    series: [
      {
        name: '申请类型',
        type: 'pie',
        radius: '50%',
        data: data.map(item => ({ value: item.value, name: item.label })),
      },
    ],
  })
}

const loadStats = async () => {
  const res = await fetchOverview()
  summary.leave = res.data.data.summary.leave
  summary.scholarship = res.data.data.summary.scholarship
  summary.seat = res.data.data.summary.seat
  initChart(res.data.data.type_ratio)
}

onMounted(loadStats)
</script>

<style scoped>
.stat-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}
.stat-item {
  text-align: center;
}
.stat-title {
  color: #606266;
  margin-bottom: 12px;
}
.stat-value {
  font-size: 28px;
  font-weight: 700;
}
.chart {
  width: 100%;
  height: 360px;
}
</style>
