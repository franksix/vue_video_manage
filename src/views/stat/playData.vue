<template>
    <div class="chart-container">
        <el-card class="box-card">
            <template #header>
                <div class="card-header">
                    <span>视频播放量趋势</span>
                </div>
            </template>
            <div class="chart-box">
                <!-- 加了 v-loading，加载时会有转圈动画 -->
                <v-chart class="chart" :option="option" autoresize v-loading="loading" />
            </div>
        </el-card>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart } from 'echarts/charts'
import { TitleComponent, TooltipComponent, LegendComponent, GridComponent } from 'echarts/components'
import VChart from 'vue-echarts'
import { getPlayChartData } from '@/api/list.js' // 👈 引入接口

use([CanvasRenderer, LineChart, TitleComponent, TooltipComponent, LegendComponent, GridComponent])

const loading = ref(false)

// 初始状态为空
const option = ref({
    tooltip: { trigger: 'axis' },
    legend: { data: ['总播放量'] }, // 名字改一下
    grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: { 
        type: 'category', 
        boundaryGap: false, 
        data: [],
        axisLabel: {
            rotate: 30 // 👈 日期如果太长，倾斜 30 度显示，防止重叠
        }
    },
    yAxis: { type: 'value' },
    series: [{
        name: '总播放量',
        type: 'line',
        smooth: true,
        data: [],
        areaStyle: { color: 'rgba(64, 158, 255, 0.2)' },
        itemStyle: { color: '#409EFF' }
    }]
})

// 获取数据并更新图表
const fetchData = async () => {
    loading.value = true
    try {
        const res = await getPlayChartData()
        // 把后端传来的数组塞给图表
        option.value.xAxis.data = res.data.days
        option.value.series[0].data = res.data.values
    } catch (error) {
        console.error('获取图表数据失败', error)
    } finally {
        loading.value = false
    }
}

onMounted(() => {
    fetchData()
})
</script>

<style scoped>
/* 你原来的样式保留不动 */
.chart-container { padding: 20px; background-color: #f5f7fa; height: 100%; }
.box-card { height: 100%; }
.card-header { font-weight: bold; font-size: 16px; }
.chart-box { width: 100%; height: calc(100vh - 180px); }
</style>