<template>
  <div class="article-notification-wrapper">
    
    <!-- Состояние ожидания -->
    <div v-if="!article" class="waiting-state">
      <span class="loader"></span> Ожидание новых статей...
    </div>

    <!-- Карточка пришедшей статьи -->
    <div v-else class="article-card">
      <div class="card-header">
        <span class="badge"> Новая статья! </span>
      </div>
      
      <!-- Замените .title и .content на реальные поля вашей модели Article -->
      <h3 class="article-title">{{ article.title }}</h3>
      <p class="article-excerpt">{{ article.content }}</p>
      
      <div class="card-footer">
        <span class="article-id">ID статьи: {{ article.id }}</span>
        <button @click="clearArticle" class="close-btn">Скрыть</button>
      </div>
    </div>

  </div>
</template>

<script>
export default {
  data() {
    return {
      article: null,
    };
  },
  created() {
    // Проверяем, что классический Echo инициализировался глобально
    if (window.Echo) {
      console.log('Подключаемся к каналу "test" и ждем NewArticleEvent...');
      
      window.Echo.channel('test')
        .listen('NewArticleEvent', (data) => {
          console.log('Событие успешно поймано фронтендом:', data);
          this.article = data.article;
        });
    } else {
      console.error('Критическая ошибка: window.Echo не найден в системе!');
    }
  },
  methods: {
    // Метод для скрытия уведомления
    clearArticle() {
      this.article = null;
    }
  }
}
</script>


<style scoped>
.article-notification-wrapper {
  max-width: 400px;
  margin: 20px auto;
  font-family: sans-serif;
}

.waiting-state {
  padding: 20px;
  text-align: center;
  color: #6b7280;
  background: #f3f4f6;
  border-radius: 8px;
}

.article-card {
  background: #ffffff;
  border-left: 4px solid #3b82f6;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
  padding: 16px;
  border-radius: 8px;
  animation: slideIn 0.3s ease-out;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.badge {
  background-color: #3b82f6;
  color: white;
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: bold;
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateY(-10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
