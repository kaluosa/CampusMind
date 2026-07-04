import request from './request'

export function login(data) {
  return request.post('/user/login', data)
}

export function changePassword(data) {
  return request.post('/user/change-password', data)
}

export function getProfile() {
  return request.get('/user/profile')
}

export function updateProfile(data) {
  return request.put('/user/profile', data)
}

export function createUser(data) {
  return request.post('/user/admin/create', data)
}

export function resetPassword(data) {
  return request.post('/user/admin/reset-password', data)
}

export function listUsers(params) {
  return request.get('/user/admin/list', { params })
}
