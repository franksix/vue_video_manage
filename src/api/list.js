import http from '@/utils/http'

// ========== 视频管理接口 ==========
export const getVideoList = (videoType = '') => {
    return http({ url: '/videoList', method: 'get', params: { videoType } })
}

export const deleteVideo = (id) => {
    return http({ url: '/videoDelete', method: 'delete', params: { id } })
}

export const updateVideo = (data) => {
    return http({ url: '/videoEdit', method: 'put', data })
}

// ========== 数据统计图表接口 ==========
export const getPlayChartData = () => {
    return http({ url: '/chart/play', method: 'get' })
}

export const getZanChartData = () => {
    return http({ url: '/chart/zan', method: 'get' })
}

export const getAreaChartData = () => {
    return http({ url: '/chart/area', method: 'get' })
}

// ========== 用户相关接口 ==========
export const loginApi = (data) => {
    return http({ url: '/login', method: 'post', data })
}

export const registerApi = (data) => {
    return http({ url: '/register', method: 'post', data })
}

export const getUserInfoApi = (username) => {
    return http({ url: '/user/info', method: 'get', params: { username } })
}

export const updateUserInfoApi = (data) => {
    return http({ url: '/user/info', method: 'put', data })
}

export const updatePasswordApi = (data) => {
    return http({ url: '/user/password', method: 'put', data })
}

// 👇 核心修复：去掉了 headers 里的 Content-Type
export const uploadAvatarApi = (formData) => {
    return http({ 
        url: '/user/upload-avatar', 
        method: 'post', 
        data: formData
    })
}

export const uploadVideoApi = (formData) => {
    return http({ 
        url: 'http://127.0.0.1:5000/video/upload', // 👈 绕过代理，直接打后端
        method: 'post', 
        data: formData,
        timeout: 0 // 👈 取消 axios 的超时限制，3G 文件传半天也不断开
    })
}

export const addVideoApi = (data) => {
    return http({ url: '/videoAdd', method: 'post', data })
}

export const uploadChunkApi = (formData) => {
    return http({ url: '/video/upload_chunk', method: 'post', data: formData,timeout: 0 })
}

export const mergeChunksApi = (data) => {
    return http({ url: '/video/merge_chunks', method: 'post', data,timeout: 0 })
}