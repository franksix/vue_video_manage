<template>
    <div class="video_container">
        <!-- 顶部操作区 -->
        <div class="header-action">
            <el-form :inline="true" :model="formInline" class="demo-form-inline" @submit.prevent>
                <el-form-item label="视频类型">
                    <el-autocomplete 
                        v-model="formInline.videoType" 
                        :fetch-suggestions="querySearch" 
                        placeholder="请输入类型"
                        clearable 
                        style="width: 200px" 
                        popper-class="custom-autocomplete"
                        @clear="onSubmit" 
                        @select="onSubmit"
                        @keydown.enter.prevent="onSubmit">
                    </el-autocomplete>
                </el-form-item>
                <el-form-item>
                    <el-button type="primary" @click="onSubmit">查询</el-button>
                </el-form-item>
            </el-form>

            <!-- 👇 新增：上传视频按钮 -->
            <el-button type="success" @click="openAddDialog">
                <el-icon><Plus /></el-icon> 上传新视频
            </el-button>
        </div>

        <!-- 表格 -->
        <div class="table-wrap">
            <el-table :data="tableData" v-loading="tableLoading" height="100%" style="width: 100%" border>
                <el-table-column type="index" :index="indexMethod" label="序号" align="center" width="80" />
                <el-table-column prop="videoTitle" label="视频标题" align="center" />
                <el-table-column prop="videoArea" label="视频分区" align="center" />
                <el-table-column prop="pushDate" label="发布时间" align="center" />
                <el-table-column prop="videoType" label="视频类型" align="center" />
                <el-table-column prop="videoDesc" label="视频简介" align="center" />
                <el-table-column fixed="right" label="操作" align="center" min-width="180">
                    <template #default="scoped">
                        <el-button size="small" type="success" @click="seeVideo(scoped.$index, scoped.row)">查看</el-button>
                        <el-button size="small" type="warning" @click="handleEdit(scoped.$index, scoped.row)">编辑</el-button>
                        <el-button size="small" type="danger" @click="deleteUser(scoped.$index, scoped.row)">删除</el-button>
                    </template>
                </el-table-column>
            </el-table>
        </div>

        <el-pagination v-model:current-page="page.currentPage" v-model:page-size="page.pageSize"
            :page-sizes="[5, 10, 15, 20]" style="margin-top: 15px; flex-shrink: 0"
            layout="total,sizes,prev,pager,next,jumper" :total="page.total" />

        <!-- 👇 新增：上传视频弹窗 -->
        <el-dialog v-model="addDialogVisible" title="上传新视频" width="600px" @close="resetAddForm">
            <el-form ref="addFormRef" :model="addForm" :rules="addRules" label-width="100px">
                
                <!-- 视频上传区 -->
                <el-form-item label="视频文件" prop="videoUrl">
                    <el-upload
                        class="video-uploader"
                        action=""
                        :show-file-list="false"
                        :http-request="customVideoUpload"
                        :on-progress="handleProgress"
                        accept="video/*"
                    >
                        <!-- 如果有链接了，显示上传成功 -->
                        <div v-if="addForm.videoUrl" class="upload-success">
                            <el-icon color="#67C23A" size="30"><CircleCheck /></el-icon>
                            <span>视频已就绪</span>
                        </div>
                        <!-- 否则显示上传框 -->
                        <div v-else class="upload-placeholder" v-loading="uploading">
                            <el-icon size="40" color="#8c939d"><UploadFilled /></el-icon>
                            <div class="el-upload__text">点击或拖拽视频到这里</div>
                        </div>
                    </el-upload>
                    
                    <!-- 进度条 -->
                    <el-progress 
                        v-if="uploading" 
                        :percentage="uploadProgress" 
                        :status="uploadProgress === 100 ? 'success' : ''" 
                        style="width: 100%; margin-top: 10px;"
                    />
                </el-form-item>

                <el-form-item label="视频标题" prop="videoTitle">
                    <el-input v-model="addForm.videoTitle" placeholder="请输入视频标题" />
                </el-form-item>
                
                <el-form-item label="视频分区" prop="videoArea">
                    <el-input v-model="addForm.videoArea" placeholder="如：生活/搞笑" />
                </el-form-item>

                <el-form-item label="视频类型" prop="videoType">
                    <el-select v-model="addForm.videoType" placeholder="请选择类型" style="width: 100%">
                        <el-option label="原创" value="原创" />
                        <el-option label="转载" value="转载" />
                    </el-select>
                </el-form-item>

                <el-form-item label="视频简介" prop="videoDesc">
                    <el-input v-model="addForm.videoDesc" type="textarea" :rows="3" placeholder="介绍一下视频内容" />
                </el-form-item>
            </el-form>
            
            <template #footer>
                <span class="dialog-footer">
                    <el-button @click="addDialogVisible = false">取消</el-button>
                    <el-button type="primary" @click="submitAdd" :loading="submitLoading" :disabled="!addForm.videoUrl">保存入库</el-button>
                </span>
            </template>
        </el-dialog>

        <!-- 极简视频查看弹窗（保持原样） -->
        <el-dialog v-model="videoDialogVisible" class="pure-video-dialog" :show-close="false" width="70%" top="10vh" @close="handleCloseVideo">
            <div class="video-wrapper">
                <VueVideoPlayer 
                    v-if="videoDialogVisible"
                    :src="currentVideo.videoUrl"
                    :controls="true"
                    :hover-play="false"
                    :show-device-toggle="false"
                    :muted="false"
                    style="width: 100%; height: 100%;"
                />
            </div>
        </el-dialog>
    </div>
</template>

<script setup>
import { onMounted, reactive, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
// 👇 修改后
import { getVideoList, deleteVideo, addVideoApi, uploadChunkApi, mergeChunksApi } from '@/api/list.js'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Plus, UploadFilled, CircleCheck } from '@element-plus/icons-vue'
import { VueVideoPlayer } from "@glitchlab/vue-video-player"
import "@glitchlab/vue-video-player/style.css"

const router = useRouter()

// 列表相关
const tableData = ref([])
const tableLoading = ref(false)
const formInline = reactive({ videoType: '' })
const page = reactive({ currentPage: 1, pageSize: 10, total: 0 })

// 视频查看相关
const videoDialogVisible = ref(false)
const currentVideo = reactive({ videoUrl: '' })

// 👇 新增弹窗相关
const addDialogVisible = ref(false)
const addFormRef = ref(null)
const submitLoading = ref(false)
const addForm = reactive({
    videoTitle: '', videoArea: '', videoType: '', videoDesc: '', videoUrl: ''
})
const addRules = {
    videoTitle: [{ required: true, message: '标题不能为空', trigger: 'blur' }],
    videoArea: [{ required: true, message: '分区不能为空', trigger: 'blur' }],
    videoType: [{ required: true, message: '请选择类型', trigger: 'change' }]
}

// 上传进度相关
const uploading = ref(false)
const uploadProgress = ref(0)

const typeOptions = [{ value: '原创' }, { value: '转载' }]

const querySearch = (queryString, cb) => {
    if (!queryString) { cb([]); return }
    cb(typeOptions.filter(item => item.value.includes(queryString)))
}

const indexMethod = (index) => {
    return (page.currentPage - 1) * page.pageSize + index + 1
}

const onSubmit = () => {
    page.currentPage = 1
    getList()
}

async function getList() {
    tableLoading.value = true
    try {
        const res = await getVideoList(formInline.videoType)
        const allData = res.data.data || []
        page.total = allData.length
        const start = (page.currentPage - 1) * page.pageSize
        const end = start + page.pageSize
        tableData.value = allData.slice(start, end)
    } catch (error) {
        ElMessage.error('获取视频列表失败')
    } finally {
        tableLoading.value = false
    }
}

const seeVideo = (index, row) => {
    currentVideo.videoUrl = row.videoUrl
    videoDialogVisible.value = true
}

const handleCloseVideo = () => {
    videoDialogVisible.value = false
}

const handleEdit = (index, row) => {
    router.push({ path: '/video/edit', query: { videoId: row.videoId } })
}

const deleteUser = (index, row) => {
    ElMessageBox.confirm(`确定要删除《${row.videoTitle}》吗？`, '系统提示', {
        confirmButtonText: '确定删除', cancelButtonText: '取消', type: 'warning',
    }).then(async () => {
        try {
            await deleteVideo(row.videoId)
            ElMessage.success('删除成功')
            if (tableData.value.length === 1 && page.currentPage > 1) page.currentPage -= 1
            getList() 
        } catch (error) {
            ElMessage.error('删除失败')
        }
    }).catch(() => {})
}

// 👇 打开新增弹窗
const openAddDialog = () => {
    addDialogVisible.value = true
}

// 👇 处理视频上传进度
const handleProgress = (event) => {
    uploadProgress.value = Math.floor(event.percent)
}

// 👇 自定义视频上传逻辑（切片上传终极版）
const customVideoUpload = async (options) => {
    const file = options.file
    const chunkSize = 5 * 1024 * 1024 // 每块 5MB (非常稳定)
    const totalChunks = Math.ceil(file.size / chunkSize)
    const chunkName = Date.now().toString() // 简单用时间戳做临时文件夹名
    
    uploading.value = true
    uploadProgress.value = 0
    
    try {
        // 循环切割并上传
        for (let i = 0; i < totalChunks; i++) {
            const start = i * chunkSize
            const end = Math.min(file.size, start + chunkSize)
            const chunk = file.slice(start, end)
            
            const formData = new FormData()
            formData.append('chunk', chunk)
            formData.append('index', i)
            formData.append('chunkName', chunkName)
            
            // 上传单个切片
            await uploadChunkApi(formData)
            
            // 计算进度百分比
            uploadProgress.value = Math.floor(((i + 1) / totalChunks) * 100)
        }
        ElMessage.info('切片上传完毕，正在合并视频...')
        
        // 切片全部传完，通知后端合并
        const mergeRes = await mergeChunksApi({
            chunkName: chunkName,
            filename: file.name,
            totalChunks: totalChunks
        })
        
        if (mergeRes.data.code === 200) {
            addForm.videoUrl = mergeRes.data.url
            ElMessage.success('视频上传并合并成功')
        } else {
            ElMessage.error(mergeRes.data.message)
        }
        
    } catch (error) {
        console.error(error)
        ElMessage.error('视频上传失败，请重试')
    } finally {
        uploading.value = false
    }
}

// 👇 提交新增表单
const submitAdd = async () => {
    if (!addFormRef.value) return
    await addFormRef.value.validate(async (valid) => {
        if (valid) {
            submitLoading.value = true
            try {
                await addVideoApi(addForm)
                ElMessage.success('视频添加成功')
                addDialogVisible.value = false
                onSubmit() // 刷新列表
            } catch (error) {
                ElMessage.error('添加失败')
            } finally {
                submitLoading.value = false
            }
        }
    })
}

const resetAddForm = () => {
    if (addFormRef.value) addFormRef.value.resetFields()
    addForm.videoUrl = ''
    uploadProgress.value = 0
}

watch(() => [page.currentPage, page.pageSize], () => { getList() })
onMounted(() => { getList() })
</script>

<style scoped>
.video_container {
    height: 100%;
    display: flex;
    flex-direction: column;
}

.header-action {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
}

.table-wrap {
    flex: 1;
    min-height: 0;
}

/* 👇 新增弹窗的上传框样式 */
.video-uploader {
    width: 100%;
    border: 1px dashed #d9d9d9;
    border-radius: 6px;
    cursor: pointer;
    transition: border-color 0.3s;
}
.video-uploader:hover {
    border-color: #409eff;
}
.upload-placeholder {
    padding: 30px 0;
    text-align: center;
    color: #8c939d;
}
.upload-placeholder .el-upload__text {
    margin-top: 10px;
    font-size: 14px;
}
.upload-success {
    padding: 30px 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    color: #67C23A;
    font-weight: bold;
}
</style>

<!-- 原有的全局样式保持不变 -->
<style>
.pure-video-dialog { background: transparent !important; box-shadow: none !important; border: none !important; }
.pure-video-dialog .el-dialog__header { display: none !important; }
.pure-video-dialog .el-dialog__body { padding: 0 !important; }
.video-wrapper { width: 100%; aspect-ratio: 16 / 9; background: #000; }
.custom-autocomplete .el-popper__arrow { display: none !important; }
.custom-autocomplete { border: 1px solid #e4e7ed !important; border-radius: 4px !important; box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1) !important; margin-top: 4px !important; }
.custom-autocomplete .el-autocomplete-suggestion__wrap { padding: 6px 0 !important; }
.custom-autocomplete .el-autocomplete-suggestion li { padding: 0 15px !important; line-height: 34px !important; font-size: 14px !important; color: #606266 !important; }
.custom-autocomplete .el-autocomplete-suggestion li:hover, .custom-autocomplete .el-autocomplete-suggestion li.is-hovering { background-color: #f5f7fa !important; }
.custom-autocomplete .el-autocomplete-suggestion li .highlighted { color: #409eff !important; font-weight: bold !important; }
</style>