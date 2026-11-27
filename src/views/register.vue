<template>
    <div class="login-wrap">
        <el-form class="login-container" :rules="rules" ref="ruleFormRef" :label-position="labelPosition" label-width="auto" :model="formLabelAlign" style="max-width: 600px">
            <el-form-item label="用户账号" prop="username">
                <el-input v-model="formLabelAlign.username" placeholder="请输入账号"/>
            </el-form-item>
            <el-form-item label="用户密码" prop="password">
                <el-input v-model="formLabelAlign.password" type="password" placeholder="请输入密码" show-password clearable/>
            </el-form-item>
            <el-form-item label="确认密码" prop="reType">
                <el-input v-model="formLabelAlign.reType" type="password" placeholder="请再次输入密码" show-password clearable/>
            </el-form-item>
            <el-form-item label="年龄" prop="age">
                <el-input v-model="formLabelAlign.age" placeholder="请输入年龄" clearable/>
            </el-form-item>
            <el-form-item label="性别" prop="gender">
                <el-radio-group v-model="formLabelAlign.gender">
                    <el-radio :value="1" size="large">男</el-radio>
                    <el-radio :value="2" size="large">女</el-radio>
                </el-radio-group>
            </el-form-item>
            <el-form-item label="验证码" prop="code">
                <el-input v-model="formLabelAlign.code" placeholder="请输入验证码" style="flex:1"/>
                <div class="code-img">
                    <h4>px9527</h4>
                </div>
            </el-form-item>
            <el-form-item class="btn-box">
                <el-button type="primary" native-type="reset" style="width: 40%;">重置</el-button>
                <el-button type="success" native-type="submit" style="width: 40%;" @click.prevent="submitForm">注册</el-button>
            </el-form-item>
            <el-form-item class="tologin">
                <router-link class="link-div" to="/">已有账号？去登陆</router-link>
            </el-form-item>
        </el-form>
    </div>
</template>

<script setup>
import { onMounted,reactive,ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'

const router = useRouter()
const labelPosition = ref('right')
const remember = ref(false)
const ruleFormRef = ref()
const formLabelAlign = reactive({
    username:'',
    password:'',
    code:'',
    reType:'',
    age:'',
    gender:1,
})
const rules = reactive({
    username:[
        { required:true,message:'请输入用户名',trigger:'blur' },
    ],
    password:[
        { required:true,message:'请输入密码',trigger:'blur' },
    ],
    reType:[
        { required:true,message:'请输入确认密码',trigger:'blur' },
    ],
    age:[
        { required:true,message:'请输入年龄',trigger:'blur' },
    ],
    gender:[
        { required:true,message:'请选择性别',trigger:'blur' },
    ],
    code:[
        { required:true,message:'请输入验证码',trigger:'blur' },
    ],
})
const submitForm = ()=>{
    ruleFormRef.value.validate((valid,fields) => {
        if(valid){
            if (formLabelAlign.password !== formLabelAlign.reType) {
                ElMessage.error("两次密码输入不一致")
                return false;
            }
            if (formLabelAlign.code !== 'px9527') {
                ElMessage.error('验证码错误')
                return false;
            }
            
            sessionStorage.setItem('registerForm',JSON.stringify({
                username:formLabelAlign.username,
                code:formLabelAlign.code,
                password:formLabelAlign.password,
                reType:formLabelAlign.reType,
                age:formLabelAlign.age,
                gender:formLabelAlign.gender,
            }))

            ElMessage.success(`用户${formLabelAlign.username}，注册成功！`)
            router.push('/login')
        } else {
            ElMessage.error('验证失败')
        }
    })
}
const rememberStatus = (status) => {
    console.log(status);
    remember.value = status
    if (status){
        sessionStorage.setItem('formLabelAlign',JSON.stringify({...formLabelAlign,status:remember.value}))
    } else {
        sessionStorage.removeItem('formLabelAlign')
    }
}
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
::v-deep(.btn-box>.el-form-item__content){
    display: flex;
    justify-content: space-between;
}
::v-deep(.tologin>.el-form-item__content) {
    display: flex;
    justify-content: flex-end;
}
</style>