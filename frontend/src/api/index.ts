import api from './request'

// 账号相关
export const accountApi = {
  login: (data: { username: string; password: string }) =>
    api.post('/api/account/login', data),
  register: (data: { username: string; password: string; nickname: string }) =>
    api.post('/api/account/register', data),
  guest: () => api.post('/api/account/guest'),
}

// 角色相关
export const characterApi = {
  me: () => api.get('/api/character/me'),
  update: (data: any) => api.put('/api/character/me', data),
}

// 产品相关
export const productApi = {
  all: () => api.get('/api/product/all'),
}

// 任务相关
export const taskApi = {
  tutorial: () => api.get('/api/task/tutorial'),
  daily: () => api.get('/api/task/daily'),
  submit: (data: { task_id: number; budget: number; decision_points: string[] }) =>
    api.post('/api/task/submit', data),
}
