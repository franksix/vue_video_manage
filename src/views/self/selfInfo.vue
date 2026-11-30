<template>
    <div class="info-container">
        <el-card class="box-card">
            <template #header>
                <div class="card-header">
                    <span>个人资料</span>
                </div>
            </template>

            <div class="info-content">
                <!-- 左侧：头像上传 -->
                <div class="avatar-section">
                    <el-upload
                        class="avatar-uploader"
                        action=""
                        :show-file-list="false"
                        :http-request="customUpload"
                        :before-upload="beforeAvatarUpload"
                    >
                        <img v-if="form.avatar" :src="form.avatar" class="avatar" />
                        <el-icon v-else class="avatar-uploader-icon"><Plus /></el-icon>
                        <div class="avatar-tip">点击更换头像</div>
                    </el-upload>
                </div>

                <!-- 右侧：表单 -->
                <div class="form-section">
                    <el-form :model="form" label-width="80px" v-loading="loading">
                        <el-form-item label="用户名">
                            <el-input v-model="form.username" disabled />
                        </el-form-item>
                        <el-form-item label="昵称">
                            <el-input v-model="form.nickname" placeholder="请输入昵称" />
                        </el-form-item>
                        <el-form-item label="邮箱">
                            <el-input v-model="form.email" placeholder="请输入邮箱" />
                        </el-form-item>
                        <el-form-item label="手机号">
                            <el-input v-model="form.phone" placeholder="请输入手机号" />
                        </el-form-item>
                        <el-form-item label="个人简介">
                            <el-input v-model="form.bio" type="textarea" :rows="4" placeholder="介绍一下自己吧" />
                        </el-form-item>
                        <el-form-item>
                            <el-button type="primary" @click="saveInfo" :loading="saveLoading">保存修改</el-button>
                        </el-form-item>
                    </el-form>
                </div>
            </div>
        </el-card>
    </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { getUserInfoApi, updateUserInfoApi, uploadAvatarApi } from '@/api/list.js'
import { ElMessage } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const loading = ref(false)
const saveLoading = ref(false)

const form = reactive({
    username: '',
    nickname: '',
    email: '',
    phone: '',
    bio: '',
    avatar: ''
})

// 获取数据
const fetchData = async () => {
    const username = localStorage.getItem('username')
    if (!username) {
        ElMessage.warning('请先登录')
        router.push('/login')
        return
    }

    loading.value = true
    try {
        const res = await getUserInfoApi(username)
        if (res.data.code === 200) {
            Object.assign(form, res.data.data)
        }
    } catch (error) {
        ElMessage.error('获取个人信息失败')
    } finally {
        loading.value = false
    }
}

// 上传前校验
const beforeAvatarUpload = (file) => {
    const isJPGORPNG = file.type === 'image/jpeg' || file.type === 'image/png'
    const isLt2M = file.size / 1024 / 1024 < 2

    if (!isJPGORPNG) {
        ElMessage.error('头像只能是 JPG 或 PNG 格式!')
    }
    if (!isLt2M) {
        ElMessage.error('头像大小不能超过 2MB!')
    }
    return isJPGORPNG && isLt2M
}

// 自定义上传逻辑
const customUpload = async (options) => {
    const formData = new FormData()
    formData.append('file', options.file)

    try {
        const res = await uploadAvatarApi(formData)
        if (res.data.code === 200) {
            form.avatar = res.data.url 
            ElMessage.success('头像上传成功')
        } else {
            ElMessage.error(res.data.message)
        }
    } catch (error) {
        ElMessage.error('头像上传失败')
    }
}

// 保存信息
const saveInfo = async () => {
    saveLoading.value = true
    try {
        const res = await updateUserInfoApi(form)
        if (res.data.code === 200) {
            ElMessage.success('信息保存成功')
        } else {
            ElMessage.error(res.data.message)
        }
    } catch (error) {
        ElMessage.error('保存失败')
    } finally {
        saveLoading.value = false
    }
}

onMounted(() => {
    fetchData()
})
</script>

<style scoped>
.info-container {
    padding: 30px;
    background-color: #f5f7fa;
    height: 100%;
}

.box-card {
    max-width: 900px;
    margin: 0 auto;
    border-radius: 8px;
}

.card-header {
    font-weight: bold;
    font-size: 18px;
}

.info-content {
    display: flex;
    gap: 40px;
    padding: 20px;
}

.avatar-section {
    flex-shrink: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
}

.avatar-uploader {
    width: 150px;
    height: 150px;
    border: 1px dashed #d9d9d9;
    border-radius: 50%;
    cursor: pointer;
    position: relative;
    overflow: hidden;
    transition: all 0.3s;
    display: flex;
    justify-content: center;
    align-items: center;
}

.avatar-uploader:hover {
    border-color: #409eff;
}

/* 👇 强制 el-upload 内部容器撑满 */
.avatar-uploader :deep(.el-upload) {
    width: 100%;
    height: 100%;
    display: flex;
    justify-content: center;
    align-items: center;
}

/* 👇 头像完美填充 */
.avatar {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}

.avatar-uploader-icon {
    font-size: 28px;
    color: #8c939d;
}

.avatar-tip {
    position: absolute;
    bottom: 0;
    width: 100%;
    background: rgba(0, 0, 0, 0.5);
    color: white;
    text-align: center;
    padding: 5px 0;
    font-size: 12px;
    opacity: 0;
    transition: opacity 0.3s;
}

.avatar-uploader:hover .avatar-tip {
    opacity: 1;
}

.form-section {
    flex: 1;
}
</style>