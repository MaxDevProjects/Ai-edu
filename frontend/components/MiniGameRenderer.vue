<template>
  <div class="space-y-4">
    <div v-if="miniGame.type === 'quiz'">
      <p class="font-semibold">{{ miniGame.prompt }}</p>
      <button
        v-for="option in miniGame.options"
        :key="option"
        class="w-full bg-white/10 rounded-lg p-3 hover:bg-white/20 text-left"
        @click="$emit('answer', option)"
      >
        {{ option }}
      </button>
    </div>
    <div v-else-if="miniGame.type === 'cloze'">
      <p class="font-semibold">{{ miniGame.prompt }}</p>
      <input
        class="w-full bg-night border border-white/20 rounded-lg p-3"
        type="text"
        :placeholder="'Réponse'"
        @input="$emit('answer', ($event.target as HTMLInputElement).value)"
      >
    </div>
    <div v-else-if="miniGame.type === 'mission'">
      <p class="font-semibold">{{ miniGame.prompt }}</p>
      <p class="text-sm text-white/70">Mission IRL à réaliser.</p>
    </div>
    <div v-else>
      <p class="font-semibold">{{ miniGame.prompt }}</p>
      <p class="text-sm text-white/70">Mini-jeu à venir.</p>
    </div>
  </div>
</template>

<script setup lang="ts">
type MiniGame = {
  id: string
  type: 'quiz' | 'cloze' | 'mission' | 'match'
  prompt: string
  options?: string[]
}

defineProps<{ miniGame: MiniGame }>()
defineEmits<{ (e: 'answer', payload: string): void }>()
</script>
