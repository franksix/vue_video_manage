<template>
    <div class="chart-container">
        <el-row :gutter="20">
            <!-- 左侧：雷达图 -->
            <el-col :span="12">
                <el-card class="box-card">
                    <template #header>
                        <div class="card-header">
                            <span>各分区总播放量（雷达图）</span>
                        </div>
                    </template>
                    <div class="chart-box">
                        <v-chart class="chart" :option="radarOption" autoresize v-loading="loading" />
                    </div>
                </el-card>
            </el-col>

            <!-- 右侧：条形图 -->
            <el-col :span="12">
                <el-card class="box-card">
                    <template #header>
                        <div class="card-header">
                            <span>各分区视频数量（条形图）</span>
                        </div>
                    </template>
                    <div class="chart-box">
                        <v-chart class="chart" :option="barOption" autoresize v-loading="loading" />
                    </div>
                </el-card>
            </el-col>
        </el-row>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
// 👇 改成引入 BarChart（条形图）
import { RadarChart, BarChart } from 'echarts/charts'
import { TitleComponent, TooltipComponent, LegendComponent, GridComponent } from 'echarts/components'
import VChart from 'vue-echarts'
import { getAreaChartData } from '@/api/list.js'

// 记得把 GridComponent 注册进去，条形图需要它
use([CanvasRenderer, RadarChart, BarChart, TitleComponent, TooltipComponent, LegendComponent, GridComponent])

const loading = ref(false)

// 雷达图配置（保持不变）
const radarOption = ref({
    tooltip: {},
    radar: {
        indicator: [], 
        radius: '65%'
    },
    series: [{
        name: '分区播放量',
        type: 'radar',
        data: [
            {
                value: [], 
                name: '总播放量',
                areaStyle: { color: 'rgba(64, 158, 255, 0.4)' },
                itemStyle: { color: '#409EFF' }
            }
        ]
    }]
})

// 👇 条形图配置
const barOption = ref({
    tooltip: {
        trigger: 'axis',
        axisPointer: { type: 'shadow' },
        formatter: '{b}: {c} 个视频'
    },
    grid: {
        left: '3%',
        right: '4%',
        bottom: '3%',
        containLabel: true
    },
    xAxis: {
        type: 'value',
        minInterval: 1, // 强制 X 轴显示整数
        splitLine: { show: false } // 隐藏网格线，让画面更干净
    },
    yAxis: {
        type: 'category',
        data: [], // 动态填充分区名称
        axisLabel: {
            color: '#606266',
            fontSize: 14
        }
    },
    series: [{
        name: '视频数量',
        type: 'bar',
        data: [], // 动态填充数量
        barWidth: '40%', // 柱子的宽度
        itemStyle: {
            // 给柱子加点渐变色，好看一点
            color: {
                type: 'linear',
                x: 0, y: 0, x2: 1, y2: 0,
                colorStops: [
                    { offset: 0, color: '#83bff6' },
                    { offset: 1, color: '#188df0' }
                ]
            },
            borderRadius: [0, 4, 4, 0] // 柱子右侧圆角
        },
        label: {
            show: true,
            position: 'right', // 数字显示在柱子右侧
            formatter: '{c} 个'
        }
    }]
})

const fetchData = async () => {
    loading.value = true
    try {
        const res = await getAreaChartData()
        
        // 1. 渲染雷达图
        const radarData = res.data.radarData
        radarOption.value.radar.indicator = radarData.areas.map(area => {
            return { name: area, max: Math.max(...radarData.values) * 1.2 }
        })
        radarOption.value.series[0].data[0].value = radarData.values

        // 2. 渲染条形图
        const treemapData = res.data.treemapData
        
        // 条形图的 Y 轴是分类，X 轴是数值
        // 为了让数量多的排在上面，我们可以排个序
        treemapData.sort((a, b) => a.value - b.value) 
        
        barOption.value.yAxis.data = treemapData.map(item => item.name)
        barOption.value.series[0].data = treemapData.map(item => item.value)

    } catch (error) {
        console.error('获取分区图表数据失败', error)
    } finally {
        loading.value = false
    }
}

onMounted(() => {
    fetchData()
})
</script>

<style scoped>
.chart-container {
    padding: 20px;
    background-color: #f5f7fa;
    height: 100%;
}

.box-card {
    height: 100%;
}

.card-header {
    font-weight: bold;
    font-size: 16px;
}

.chart-box {
    width: 100%;
    height: calc(100vh - 180px); 
}
</style>