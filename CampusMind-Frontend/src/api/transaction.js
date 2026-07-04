import request from './request'

export function submitApplication(data) {
  return request.post('/transaction/submit', data)
}

export function getMyApplications(params) {
  return request.get('/transaction/mine', { params })
}

export function listApplications(params) {
  return request.get('/transaction/list', { params })
}

export function approveApplication(transactionId, data) {
  return request.post(`/transaction/approve/${transactionId}`, data)
}
