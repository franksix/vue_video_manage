<template>
    <div class="header-box">
        <!-- 左侧：网站名称 -->
        <div class="title">
            <span class="site-name">frank个人视频网站</span>
        </div>
        
        <!-- 右侧：退出登录按钮 -->
        <div class="right-action">
            <el-button type="danger" plain size="small" @click="handleLogout">
                退出登录
            </el-button>
        </div>
    </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'

const router = useRouter()

// 退出登录逻辑
const handleLogout = async () => {
    try {
        await ElMessageBox.confirm('确定要退出登录吗？', '系统提示', {
            confirmButtonText: '确定退出',
            cancelButtonText: '取消',
            type: 'warning',
        })
        
        // 1. 清除本地存储的登录凭证
        localStorage.removeItem('username') 
        sessionStorage.clear() 
        
        // 2. 提示成功
        ElMessage.success('已安全退出')
        
        // 3. 跳转回登录页
        router.push('/login')
        
    } catch (error) {
        // 用户点击了取消
        ElMessage.info('已取消')
    }
}
</script>

<style scoped>
.header-box {
    display: flex;
    justify-content: space-between;
    align-items: center;
    height: 100%;
    padding: 0 20px;
    background-color: #334157;
}

.title {
    display: flex;
    align-items: center;
}

.site-name {
    font-size: 20px;
    font-weight: bold;
    color: #fff; 
    letter-spacing: 2px;
}

.right-action {
    display: flex;
    align-items: center;
}
</style>