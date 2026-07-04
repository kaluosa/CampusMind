<template>
  <el-card>
    <h2>知识库问答</h2>
    <el-form :model="form" label-position="top" style="max-width: 700px; margin-bottom: 24px;">
      <el-form-item label="问题">
        <el-input type="textarea" v-model="form.question" rows="3" />
      </el-form-item>
      <el-button type="primary" @click="ask">提问</el-button>
    </el-form>
    <div v-if="answer">
      <el-card>
        <p><strong>回答：</strong>{{ answer }}</p>
        <p><strong>来源：</strong>{{ source }}</p>
      </el-card>
    </div>
  </el-card>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { ElMessage } from 'element-plus'
import { askQuestion } from '../../api/kb'

const form = reactive({ question: '' })
const answer = ref('')
const source = ref('')

const ask = async () => {
  if (!form.question) {
    ElMessage.warning('请输入问题')
    return
  }
  try {
    const res = await askQuestion({ question: form.question })
    answer.value = res.data.data.answer
    source.value = res.data.data.source
  } catch (error) {
    console.error(error)
    ElMessage.error('知识问答请求失败，请稍后重试')
  }
}
</script>
