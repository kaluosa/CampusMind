import request from './request'

export function listMyNotices(params) {
  return request.get('/notice/mine', { params })
}

export function markNoticeRead(noticeId) {
  return request.post(`/notice/read/${noticeId}`)
}

export function publishNotice(data) {
  return request.post('/notice/publish', data)
}
