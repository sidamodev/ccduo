import 'bootstrap/dist/css/bootstrap.min.css'
import 'bootstrap'
import '@nanoandrew4/vue3-carousel-3d/dist/style.css'
// import fonts
import '@/assets/fonts.css'
import { FontAwesomeIcon } from "@fortawesome/vue-fontawesome";
import { library } from "@fortawesome/fontawesome-svg-core";
import { faPhone } from "@fortawesome/free-solid-svg-icons";
library.add(faPhone);
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import piniaPluginPersistedstate from 'pinia-plugin-persistedstate'

import App from './App.vue'
import router from './router'
import { Carousel3dPlugin } from '@nanoandrew4/vue3-carousel-3d'

const app = createApp(App)
const pinia = createPinia()
pinia.use(piniaPluginPersistedstate)
app.use(pinia)
app.use(router)
app.use(Carousel3dPlugin)

app.mount('#app')
