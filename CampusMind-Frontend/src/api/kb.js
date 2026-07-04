import request from './request'

export function uploadDocument(formData) {
  return request.post('/kb/upload', formData)
}

export function listDocuments(params) {
  return request.get('/kb/list', { params })
}

export function deleteDocument(id) {
  return request.delete(`/kb/delete/${id}`)
}

export function askQuestion(data) {
  return request.post('/kb/qa', data)
}

export function qaHistory(data) {
  return request.post('/kb/qa/history', data)
}
