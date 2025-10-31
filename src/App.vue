<script setup>
import Header from '@/components/Header.vue';
import Footer from '@/components/Footer.vue';
</script>

<template>
  <div id="app">
    <Header />
      <router-view class="routerView"/>
    <Footer class="footer" />
  </div>
</template>

<style>
#app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.routerView {
  flex: 1;
  overflow: auto;
}
</style>
