<template>
    <div class="header-box">
        <div class="title">
            <el-avatar src="https://gamecms-res-hw.sl916.com/official_website_resource/60001/4/PICTURE/20261103/pc-8_af2a8dfa52f84a18a0b9191e2c420eab.jpg" />
            <span style="margin-left: 10px;">frank个人视频网站</span>
        </div>
        <el-dropdown>
            <span class="el-dropdown-link">
                Dropdown List<el-icon class="el-icon--right"><ArrowDown /></el-icon>
            </span>
            <template #dropdown>
                <el-dropdown-menu>
                    <el-dropdown-item :icon="User">个人中心</el-dropdown-item>
                    <el-dropdown-item :icon="EditPen">修改密码</el-dropdown-item>
                    <el-dropdown-item :icon="SwitchButton">安全退出</el-dropdown-item>
                </el-dropdown-menu>
            </template>
        </el-dropdown>
    </div>
</template>

<script setup>
import { ArrowDown, EditPen, SwitchButton, User } from '@element-plus/icons-vue';

</script>

<style scoped>
.header-box {
    width: 100%;
    height: 100%;
    box-sizing: border-box;
    background-color: #334157;
    color: white;
    padding: 0 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.title {
    display: flex;
    align-items: center;
}
.el-dropdown{
    color: white;
}
</style>