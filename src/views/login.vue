<template>
    <div class="login-wrap">
        <el-form class="login-container" :rules="rules" ref="ruleFormRef" :label-position="labelPosition"
            label-width="auto" :model="formLabelAlign" style="max-width: 600px">
            <el-form-item label="用户账号" prop="username">
                <el-input v-model="formLabelAlign.username" placeholder="请输入账号" />
            </el-form-item>
            <el-form-item label="用户密码" prop="password">
                <el-input v-model="formLabelAlign.password" type="password" placeholder="请输入密码" show-password
                    clearable />
            </el-form-item>
            <el-form-item label="验证码" prop="code">
                <el-input v-model="formLabelAlign.code" placeholder="请输入验证码" style="flex:1" />
                <div class="code-img">
                    <h4>px9527</h4>
                </div>
            </el-form-item>
            <el-form-item class="btn-box">
                <el-checkbox v-model="remember" class="remember" label="记住密码" @change="rememberStatus" size="large" />
                <router-link class="link-div" :to="{ path: '/register' }">用户注册</router-link>
            </el-form-item>
            <el-form-item class="btn-box">
                <el-button type="primary" native-type="reset" style="width: 40%;">重置</el-button>
                <el-button type="success" native-type="submit" style="width: 40%;"
                    @click.prevent="submitForm">登陆</el-button>
            </el-form-item>
        </el-form>
    </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

const router = useRouter()
const labelPosition = ref('right')
const remember = ref(false)
const ruleFormRef = ref()
const formLabelAlign = reactive({
    username: '',
    password: '',
    code: '',
})
const rules = reactive({
    username: [
        { required: true, message: '请输入用户名', trigger: 'blur' },
    ],
    password: [
        { required: true, message: '请输入密码', trigger: 'blur' },
    ],
    code: [
        { required: true, message: '请输入验证码', trigger: 'blur' },
    ],
})
const submitForm = () => {
    ruleFormRef.value.validate((valid) => {
        if (!valid) {
            ElMessage.error('验证失败')
            return
        }

        // 验证码
        if (formLabelAlign.code !== 'px9527') {
            ElMessage.error('验证码错误')
            return
        }

        // 有没有注册记录
        const raw = sessionStorage.getItem('registerForm')
        if (!raw) {
            ElMessage.error('请先注册')
            router.push('/register')
            return
        }

        // 拿输入值去和注册记录比
        const { username, password } = JSON.parse(raw)
        if (formLabelAlign.username !== username || formLabelAlign.password !== password) {
            ElMessage.error('账号或密码错误')
            return
        }

        ElMessage.success('验证成功')
        router.push('/main')
        if (remember.value) {
            sessionStorage.setItem('formLabelAlign',JSON.stringify({...formLabelAlign,status:remember.value}))
        }
    }
)
}
const rememberStatus = (status) => {
    console.log(status);
    remember.value = status
    if (status) {
        sessionStorage.setItem('formLabelAlign', JSON.stringify({ ...formLabelAlign, status: remember.value }))
    } else {
        sessionStorage.removeItem('formLabelAlign')
    }
}
onMounted(() => {
    if (sessionStorage.getItem('formLabelAlign')) {
        const { username, password, code, status } = JSON.parse(sessionStorage.getItem('formLabelAlign'))
        formLabelAlign.username = username
        formLabelAlign.password = password
        formLabelAlign.code = code
        remember.value = status
    }

})
</script>

<style scoped>
.login-wrap {
    box-sizing: border-box;
    width: 100vw;
    height: 100vh;
    background-image: url("@/assets/img/login.jpg");
    background-size: 100% 100%;
    background-repeat: no-repeat;
    display: flex;
    justify-content: center;
    align-items: center;
}

.login-container {
    width: 350px;
    padding: 35px;
    background-color: white;
    border-radius: 6px;
    box-shadow: 0 0 20px 0 #fff;
}

.el-input {
    height: 38px;
}

.code-img {
    width: 30%;
    height: 38px;
    background-color: aquamarine;
    display: flex;
    justify-content: center;
    align-items: center;
}

.link-div {
    color: red;
    text-decoration: none;
    font-family: sans-serif;
    font-size: 10px;
}

::v-deep(.btn-box>.el-form-item__content) {
    display: flex;
    justify-content: space-between;
}
</style>