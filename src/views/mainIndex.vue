<template>
    <div class="common-layout">
        <el-container class="index-con">
            <el-header class="index-header">
                <SysHeader />
            </el-header>
            <el-container>
                <el-aside width="200px" class="asideshow">
                    <LeftNav />
                </el-aside>
                <el-main>
                    <router-view></router-view>
                </el-main>
            </el-container>
        </el-container>
    </div>
</template>
<script setup>
import LeftNav from '@/components/leftNav.vue'
import SysHeader from '@/components/sysHeader.vue'
</script>
<style scoped>
.index-con {
    width: 100vw;
    height: 100vh;
}

.index-con>.el-container {
    height: calc(100vh - 60px);
}

.asideshow {
    width: 240px;
    height: 100%;
    background-color: #334157;
    margin: 0px;
}

.index-header {
    padding: 0px;
    border-left: 2px solid #333;
}
</style>