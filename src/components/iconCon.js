import * as ElementplusIconsVue from '@element-plus/icons-vue'

export function setupIcon(app) {
    for (const [key,component] of Object.entries(ElementplusIconsVue)){
        app.component(key,component)
    }
}