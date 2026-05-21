import { createApp } from 'vue';
import App from './App.vue';

// Импортируем сам плагин EchoVue
// Импортируем настройки из файла, который вы показывали ранее
import './bootstrap'; 

const app = createApp(App);

// ОБЯЗАТЕЛЬНО: регистрируем плагин во Vue

app.mount('#app');