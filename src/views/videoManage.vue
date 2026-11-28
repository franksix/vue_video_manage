<template>
    <div class="video_container">
        <el-form :inline="true" :model="formInline" class="demo-form-inline">
            <el-form-item label="视频类型">
                <el-input v-model="formInline.videoType" placeholder="请输入视频类型查询" clearable />
            </el-form-item>
            <el-form-item>
                <el-button type="primary" @click="onSubmit">查询</el-button>
            </el-form-item>
        </el-form>

        <div class="table-wrap">
            <el-table :data="tableData" height="100%" style="width: 100%" border>
                <el-table-column prop="videoId" label="id" align="center" />
                <el-table-column prop="videoTitle" label="视频标题" align="center" />
                <el-table-column prop="videoArea" label="视频分区" align="center" />
                <el-table-column prop="pushDate" label="发布时间" align="center" />
                <el-table-column prop="videoType" label="视频类型" align="center" />
                <el-table-column prop="videoDesc" label="视频简介" align="center" />
                <el-table-column fixed="right" label="操作" align="center" min-width="120">
                    <template #default="scoped">
                        <el-button size="small" type="success" @click="seeVideo(scoped.$index, scoped.row)">查看</el-button>
                        <el-button size="small" type="warning" @click="handleEdit(scoped.$index, scoped.row)">编辑</el-button>
                        <el-button size="small" type="danger" @click="deleteUser(scoped.$index, scoped.row)">删除</el-button>
                    </template>
                </el-table-column>
            </el-table>
        </div>

        <el-pagination
            v-model:current-page="page.currentPage"
            v-model:page-size="page.pageSize"
            :page-sizes="[5, 10, 15, 20]"
            style="margin-top: 15px; flex-shrink: 0"
            layout="total,sizes,prev,pager,next,jumper"
            :total="page.total"
            @size-change="handleSizeChange"
            @current-change="handleCurrentChange"
        />
    </div>
</template>

<script setup>
import { reactive, ref } from 'vue'

const tableData = ref([])
const formInline = reactive({
    videoType: ''
})
const page = reactive({
    currentPage: 1,
    pageSize: 10,
    total: 10
})
const handleSizeChange = (val) => {
    console.log(`${val} items per page`)
}
const handleCurrentChange = (val) => {
    console.log(`current page: ${val}`)
}
</script>

<style scoped>
.video_container {
    height: 100%;
    display: flex;
    flex-direction: column;
}

.table-wrap {
    flex: 1;
    min-height: 0;
}
</style>