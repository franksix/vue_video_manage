<template>
    <div class="edit-container">
        <el-card class="box-card">
            <!-- 顶部：返回和标题 -->
            <div class="header">
                <el-button @click="goBack" plain icon="ArrowLeft">返回</el-button>
                <h2>编辑视频信息</h2>
            </div>

            <!-- 表单区域 -->
            <el-form ref="editFormRef" :model="editForm" :rules="rules" label-width="100px" class="edit-form">
                <el-form-item label="视频标题" prop="videoTitle">
                    <el-input v-model="editForm.videoTitle" placeholder="请输入视频标题" />
                </el-form-item>
                
                <el-form-item label="视频分区" prop="videoArea">
                    <el-input v-model="editForm.videoArea" placeholder="请输入视频分区" />
                </el-form-item>

                <el-form-item label="视频类型" prop="videoType">
                    <el-select v-model="editForm.videoType" placeholder="请选择类型" style="width: 100%">
                        <el-option label="原创" value="原创" />
                        <el-option label="转载" value="转载" />
                    </el-select>
                </el-form-item>

                <el-form-item label="视频简介" prop="videoDesc">
                    <el-input v-model="editForm.videoDesc" type="textarea" :rows="4" placeholder="请输入视频简介" />
                </el-form-item>

                <el-form-item>
                    <el-button type="primary" @click="submitEdit" :loading="submitLoading">保存修改</el-button>
                    <el-button @click="goBack">取消</el-button>
                </el-form-item>
            </el-form>
        </el-card>
    </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { getVideoList, updateVideo } from '@/api/list.js'
import { ElMessage } from 'element-plus'

const route = useRoute()
const router = useRouter()

const editFormRef = ref(null)
const submitLoading = ref(false)

const editForm = reactive({
    videoId: null,
    videoTitle: '',
    videoArea: '',
    videoType: '',
    videoDesc: ''
})

// 表单校验规则
const rules = {
    videoTitle: [{ required: true, message: '标题不能为空', trigger: 'blur' }],
    videoArea: [{ required: true, message: '分区不能为空', trigger: 'blur' }],
    videoType: [{ required: true, message: '请选择视频类型', trigger: 'change' }]
}

// 页面加载时，去获取数据回显
onMounted(async () => {
    // 1. 从网址里拿到 videoId
    const videoId = Number(route.query.videoId)
    
    if (!videoId) {
        ElMessage.error('参数错误，找不到该视频')
        goBack()
        return
    }

    // 2. 调接口拉取全部数据
    try {
        const res = await getVideoList()
        const allData = res.data.data || []
        
        // 3. 找到对应 id 的那条数据
        const targetVideo = allData.find(item => item.videoId === videoId)
        
        if (targetVideo) {
            // 4. 回显到表单
            editForm.videoId = targetVideo.videoId
            editForm.videoTitle = targetVideo.videoTitle
            editForm.videoArea = targetVideo.videoArea
            editForm.videoType = targetVideo.videoType
            editForm.videoDesc = targetVideo.videoDesc
        } else {
            ElMessage.error('找不到该视频的数据')
            goBack()
        }
    } catch (error) {
        ElMessage.error('获取数据失败')
        goBack()
    }
})

// 点击保存
const submitEdit = async () => {
    if (!editFormRef.value) return
    
    await editFormRef.value.validate(async (valid) => {
        if (valid) {
            submitLoading.value = true
            try {
                await updateVideo(editForm)
                ElMessage.success('修改成功')
                goBack() // 保存成功后，自动跳回列表页
            } catch (error) {
                ElMessage.error('修改失败')
            } finally {
                submitLoading.value = false
            }
        } else {
            ElMessage.warning('请填写必填项')
            return false
        }
    })
}

// 返回上一页（列表页）
const goBack = () => {
    router.push('/video/manage')
}
</script>

<style scoped>
/* 整个页面的背景和留白 */
.edit-container {
    padding: 30px 40px;
    background-color: #f5f7fa; /* 浅灰色背景，让白卡片凸显出来 */
    min-height: 100%;
    display: flex;
    justify-content: center;
}

/* 卡片加宽、加阴影，显得更大气 */
.box-card {
    width: 100%;
    max-width: 1000px; /* 宽度从 800 改为 1000 */
    border-radius: 8px;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.05);
}

/* 卡片内部的额外内边距（让内容不贴边） */
.box-card :deep(.el-card__body) {
    padding: 40px 50px;
}

/* 顶部的标题和返回按钮区域 */
.header {
    display: flex;
    align-items: center;
    margin-bottom: 40px;
    padding-bottom: 20px;
    border-bottom: 1px solid #ebeef5;
}

.header h2 {
    margin: 0 0 0 20px;
    color: #303133;
    font-size: 22px;
    font-weight: 500;
    letter-spacing: 1px;
}

/* 表单整体靠左，不要铺满整个卡片 */
.edit-form {
    max-width: 700px; /* 表单本身不用太宽，居中或靠左更好看 */
    margin: 0 auto; /* 让表单在卡片里居中 */
}

/* 增加每个输入项之间的垂直间距 */
.edit-form :deep(.el-form-item) {
    margin-bottom: 30px;
}

/* 输入框和选择框的高度加高，更大气 */
.edit-form :deep(.el-input__inner),
.edit-form :deep(.el-textarea__inner) {
    font-size: 15px;
}

.edit-form :deep(.el-input__inner) {
    height: 44px;
    line-height: 44px;
}

/* 调整标签的文字大小和颜色 */
.edit-form :deep(.el-form-item__label) {
    font-size: 15px;
    color: #606266;
    padding-right: 20px;
}

/* 按钮区域：居中、按钮加大 */
.edit-form :deep(.el-form-item:last-child) {
    margin-top: 50px;
    margin-bottom: 0;
    text-align: center;
    display: flex;
    justify-content: center;
}

.edit-form :deep(.el-button) {
    padding: 12px 35px;
    font-size: 15px;
    border-radius: 4px;
}
</style>