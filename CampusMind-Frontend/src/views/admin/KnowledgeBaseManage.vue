<template>
  <el-card>
    <h2>知识库管理</h2>
    <el-form ref="uploadForm" label-position="top" style="max-width: 600px; margin-bottom: 24px;" enctype="multipart/form-data">
      <el-form-item label="文档标题">
        <el-input v-model="form.title" />
      </el-form-item>
      <el-form-item label="来源">
        <el-input v-model="form.source" />
      </el-form-item>
      <el-form-item label="上传 Word 文档 (.docx)">
        <input type="file" @change="handleFileChange" accept=".docx" />
      </el-form-item>
      <el-button type="primary" @click="uploadDocument">上传并索引</el-button>
    </el-form>
    <el-table :data="documents" style="width: 100%;" v-if="documents.length">
      <el-table-column prop="title" label="标题" />
      <el-table-column prop="source" label="来源" />
      <el-table-column prop="upload_time" label="上传时间" />
      <el-table-column label="操作">
        <template #default="{ row }">
          <el-button type="danger" size="small" @click="deleteDocument(row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <div v-else style="text-align: center; color: #909399; padding: 40px 0;">暂无知识库文档</div>
  </el-card>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { ElMessage } from 'element-plus'
import { uploadDocument as uploadKbDocument, listDocuments, deleteDocument as deleteKbDocument } from '../../api/kb'

const form = reactive({ title: '', source: '' })
const file = ref(null)
const documents = ref([])

const loadDocuments = async () => {
  try {
    const res = await listDocuments({ offset: 0, limit: 50 })
    documents.value = res.data.data
  } catch (error) {
    console.error(error)
    ElMessage.error('加载知识库文档失败')
  }
}

const handleFileChange = event => {
  file.value = event.target.files[0]
}

const handleUploadDocument = async () => {
  if (!form.title || !form.source || !file.value) {
    ElMessage.warning('请填写标题、来源，并选择 .docx 文档')
    return
  }
  try {
    const formData = new FormData()
    formData.append('title', form.title)
    formData.append('source', form.source)
    formData.append('file', file.value)
    await uploadKbDocument(formData)
    ElMessage.success('文档上传成功')
    form.title = ''
    form.source = ''
    file.value = null
    await loadDocuments()
  } catch (error) {
    console.error(error)
    ElMessage.error('文档上传失败，请检查文件格式')
  }
}

const handleDeleteDocument = async id => {
  try {
    await deleteKbDocument(id)
    ElMessage.success('文档删除成功')
    await loadDocuments()
  } catch (error) {
    console.error(error)
    ElMessage.error('文档删除失败')
  }
}

loadDocuments()
</script>
