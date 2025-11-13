<template>
  <div class="grid grid-cols-2 gap-3">
    <button v-for="action in actions" :key="action.label" class="bg-white/10 rounded-xl p-4 flex items-center gap-3 hover:bg-white/20">
      <span class="text-2xl">{{ action.icon }}</span>
      <span class="text-left">
        <p class="text-xs uppercase text-white/60">{{ action.caption }}</p>
        <p class="text-base font-semibold">{{ action.label }}</p>
      </span>
    </button>
  </div>
</template>

<script setup lang="ts">
const actions = [
  { icon: '➕', label: 'Créer une aventure', caption: 'Rapide' },
  { icon: '📖', label: 'Journal', caption: 'Souvenirs' },
  { icon: '🧠', label: 'Compagnon IA', caption: 'Guidance' },
  { icon: '⚙️', label: 'Paramètres', caption: 'Foyer' }
]
</script>
