<template>
    <div class="pwd-container">
        <el-card class="box-card">
            <template #header>
                <div class="card-header">
                    <span>修改密码</span>
                </div>
            </template>

            <el-form 
                ref="pwdFormRef" 
                :model="pwdForm" 
                :rules="rules" 
                label-width="100px" 
                class="pwd-form"
            >
                <el-form-item label="旧密码" prop="oldPassword">
                    <el-input v-model="pwdForm.oldPassword" type="password" show-password placeholder="请输入旧密码" />
                </el-form-item>
                
                <el-form-item label="新密码" prop="newPassword">
                    <el-input v-model="pwdForm.newPassword" type="password" show-password placeholder="请输入新密码" />
                </el-form-item>
                
                <el-form-item label="确认新密码" prop="rePassword">
                    <el-input v-model="pwdForm.rePassword" type="password" show-password placeholder="请再次输入新密码" />
                </el-form-item>

                <el-form-item>
                    <el-button type="primary" @click="submitPwd" :loading="loading">确认修改</el-button>
                    <el-button @click="resetForm">重置</el-button>
                </el-form-item>
            </el-form>
        </el-card>
    </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { updatePasswordApi } from '@/api/list.js'
import { ElMessage } from 'element-plus'
import { useRouter } from 'vue-router'

const router = useRouter()
const pwdFormRef = ref(null)
const loading = ref(false)

const pwdForm = reactive({
    oldPassword: '',
    newPassword: '',
    rePassword: ''
})

// 自定义校验：确认密码必须和新密码一样
const validateRePassword = (rule, value, callback) => {
    if (value !== pwdForm.newPassword) {
        callback(new Error('两次输入的新密码不一致'))
    } else {
        callback()
    }
}

const rules = {
    oldPassword: [{ required: true, message: '请输入旧密码', trigger: 'blur' }],
    newPassword: [
        { required: true, message: '请输入新密码', trigger: 'blur' },
        { min: 6, message: '密码长度不能少于6位', trigger: 'blur' }
    ],
    rePassword: [
        { required: true, message: '请再次输入新密码', trigger: 'blur' },
        { validator: validateRePassword, trigger: 'blur' }
    ]
}

const submitPwd = () => {
    pwdFormRef.value.validate(async (valid) => {
        if (valid) {
            const username = localStorage.getItem('username')
            if (!username) {
                ElMessage.warning('登录失效，请重新登录')
                router.push('/login')
                return
            }

            loading.value = true
            try {
                const res = await updatePasswordApi({
                    username,
                    oldPassword: pwdForm.oldPassword,
                    newPassword: pwdForm.newPassword
                })
                
                if (res.data.code === 200) {
                    ElMessage.success('密码修改成功，请重新登录')
                    // 修改成功后清除登录状态并踢回登录页
                    localStorage.removeItem('username')
                    router.push('/login')
                } else {
                    ElMessage.error(res.data.message)
                }
            } catch (error) {
                ElMessage.error('修改失败，请稍后再试')
            } finally {
                loading.value = false
            }
        }
    })
}

const resetForm = () => {
    if (pwdFormRef.value) {
        pwdFormRef.value.resetFields()
    }
}
</script>

<style scoped>
.pwd-container {
    padding: 30px;
    background-color: #f5f7fa;
    height: 100%;
}

.box-card {
    max-width: 600px;
    margin: 0 auto;
    border-radius: 8px;
}

.card-header {
    font-weight: bold;
    font-size: 18px;
}

.pwd-form {
    padding: 20px 40px 20px 20px;
}
</style>