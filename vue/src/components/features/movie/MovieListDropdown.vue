<template>
  <div class="d-flex justify-content-end">
    <div class="dropdown mb-3">
      <button class="btn btn-sm border dropdown-toggle" type="button" data-bs-toggle="dropdown" aria-expanded="false">
        {{ dropItems.find((el) => el.selected).name }}
      </button>
      <ul class="dropdown-menu p-0 dropdown-menu-end">
        <li v-for="el in dropItems" :key="el"><a @click="dropdownSelect(el.value)" class="dropdown-item"
            :class="{ active: el.selected }" href="#">{{ el.name }}</a></li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
let id = 0
const dropItems = ref([
  {
    id: id++,
    name: '평점순',
    value: 'vote_average',
    selected: true
  },
  {
    id: id++,
    name: '개봉일순',
    value: 'release_date',
    selected: false
  },
])

const emit = defineEmits(['dropdownSort'])
const dropdownSelect = (orderKey) => {
  dropItems.value.forEach((el) => {
    if (el.value === orderKey) {
      el.selected = true
    } else {
      el.selected = false
    }
  })
  emit('dropdownSort', orderKey)
}
</script>

<style scoped>
.dropdown * {
  border-radius: 0;
}

.dropdown-item {
  font-size: small;
}
</style>