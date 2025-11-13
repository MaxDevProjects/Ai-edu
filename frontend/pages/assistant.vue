<template>
  <section class="p-6 space-y-6">
    <header>
      <p class="text-sm text-white/60">Compagnon IA</p>
      <h1 class="text-2xl font-semibold">Guide local</h1>
    </header>
    <div class="bg-white/5 rounded-3xl p-6 space-y-4">
      <p class="text-sm text-white/60">Discussion</p>
      <div class="min-h-[200px] space-y-2 text-white/80">
        <p v-for="message in messages" :key="message.id" :class="message.role === 'assistant' ? 'text-accent' : ''">
          <strong>{{ message.role === 'assistant' ? 'GnoGuide' : 'Famille' }}:</strong> {{ message.text }}
        </p>
      </div>
      <form class="flex gap-2" @submit.prevent="sendMessage">
        <input v-model="input" class="flex-1 bg-night border border-white/20 rounded-lg p-3" placeholder="Demander une idée…">
        <button type="submit" class="px-4 py-2 bg-accent text-night rounded-lg">Envoyer</button>
      </form>
      <p class="text-xs text-white/50">TODO: relier au service ia-household pour personnaliser les réponses.</p>
    </div>
  </section>
</template>

<script setup lang="ts">
const messages = ref([
  { id: '1', role: 'assistant', text: 'Salut la tribu ! Prêt·e à imaginer une nouvelle mission ?' }
])
const input = ref('')
const randomId = () => (globalThis.crypto?.randomUUID?.() ?? Math.random().toString(36).slice(2, 10))

const sendMessage = () => {
  if (!input.value) return
  messages.value.push({ id: randomId(), role: 'user', text: input.value })
  // TODO: call ia-household endpoint
  messages.value.push({ id: randomId(), role: 'assistant', text: 'Je réfléchis à une aventure adaptée…' })
  input.value = ''
}
</script>
