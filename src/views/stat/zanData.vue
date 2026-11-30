<template>
    <div class="chart-container">
        <el-card class="box-card">
            <template #header>
                <div class="card-header">
                    <span>视频点赞分类分布</span>
                </div>
            </template>
            <div class="chart-box">
                <v-chart class="chart" :option="option" autoresize v-loading="loading" />
            </div>
        </el-card>
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { PieChart } from 'echarts/charts' // 👈 这里换成了饼图
import { TitleComponent, TooltipComponent, LegendComponent } from 'echarts/components'
import VChart from 'vue-echarts'
import { getZanChartData } from '@/api/list.js'

use([CanvasRenderer, PieChart, TitleComponent, TooltipComponent, LegendComponent])

const loading = ref(false)

const option = ref({
    tooltip: {
        trigger: 'item',
        formatter: '{a} <br/>{b}: {c} ({d}%)' // 悬浮提示格式
    },
    legend: {
        orient: 'vertical',
        left: 'left'
    },
    series: [
        {
            name: '点赞来源',
            type: 'pie',
            radius: ['40%', '70%'], // 👈 数组第一个是内圈，第二个是外圈，这样就变成了环形图
            avoidLabelOverlap: false,
            itemStyle: {
                borderRadius: 10,
                borderColor: '#fff',
                borderWidth: 2
            },
            label: {
                show: false,
                position: 'center'
            },
            emphasis: {
                label: {
                    show: true,
                    fontSize: 20,
                    fontWeight: 'bold'
                }
            },
            labelLine: {
                show: false
            },
            data: [] // 初始为空
        }
    ]
})

const fetchData = async () => {
    loading.value = true
    try {
        const res = await getZanChartData()
        option.value.series[0].data = res.data.data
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