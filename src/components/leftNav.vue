<template>
    <el-menu default-active="2" router background-color="#334157" text-color="skyblue" active-text-color="#fffeee"
        class="el-menu-vertical-demo">
        <el-sub-menu index="1">
            <template #title>
                <el-icon>
                    <userFilled />
                </el-icon>
                <span>个人中心</span>
            </template>
            <el-menu-item index="/self/info">
                <el-icon>
                    <User />
                </el-icon>
                <span>个人信息</span>
            </el-menu-item>
            <el-menu-item  index="/self/pwd">
                <el-icon>
                    <editPen />
                </el-icon>
                <span>修改密码</span>
            </el-menu-item>
        </el-sub-menu>
        <el-menu-item index="/video/manage">
            <el-icon>
                <Menu />
            </el-icon>
            <span>视频管理</span>
        </el-menu-item>
        <el-sub-menu index="/stat">
            <template #title>
                <el-icon>
                    <Histogram />
                </el-icon>
                <span>数据统计</span>
            </template>
            <el-menu-item index="/stat/play">
                <el-icon>
                    <VideoPlay />
                </el-icon>
                <span>视频播放量</span>
            </el-menu-item>
            <el-menu-item index="/stat/zan">
                <el-icon>
                    <Pointer />
                </el-icon>
                <span>视频点赞数</span>
            </el-menu-item>
            <!-- 👇 新增：分区分析菜单 -->
            <el-menu-item index="/stat/area">
                <el-icon>
                    <PieChart />
                </el-icon>
                <span>分区分析</span>
            </el-menu-item>
        </el-sub-menu>
    </el-menu>
</template>

<script setup>
import { Pointer, PieChart } from '@element-plus/icons-vue';
</script>

<style scoped></style>