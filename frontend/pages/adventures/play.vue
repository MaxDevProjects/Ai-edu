<template>
  <section class="p-6 space-y-6">
    <header class="flex items-center justify-between">
      <div>
        <p class="text-sm text-white/60">Mode jeu</p>
        <h1 class="text-2xl font-semibold">Aventure en cours</h1>
      </div>
      <div class="text-right">
        <p class="text-xs text-white/60">Progression</p>
        <p class="text-lg font-semibold">{{ currentProgress }}%</p>
      </div>
    </header>

    <article class="bg-white/5 rounded-3xl p-6 space-y-4">
      <p class="text-white/70 text-sm uppercase">Narration</p>
      <p class="text-lg leading-relaxed">{{ currentNarration }}</p>
      <button class="px-4 py-2 rounded-lg border border-white/20" @click="speakNarration">
        🔊 Lire avec TTS
      </button>
    </article>

    <article class="bg-white/5 rounded-3xl p-6 space-y-4">
      <header class="flex items-center justify-between">
        <h2 class="text-lg font-semibold">Mini-jeu</h2>
        <span class="text-xs text-white/60">{{ currentMiniGame?.type }}</span>
      </header>
      <MiniGameRenderer v-if="currentMiniGame" :mini-game="currentMiniGame" @answer="handleAnswer" />
      <p v-else class="text-white/60">Chargement…</p>
    </article>

    <article class="bg-white/5 rounded-3xl p-6 space-y-2">
      <p class="text-sm text-white/60">Compagnon IA</p>
      <p>{{ aiFeedback }}</p>
    </article>
  </section>
</template>

<script setup lang="ts">
const household = useHouseholdStore()
const currentMiniGame = computed(() => household.adventures[0]?.miniGames?.[0])
const currentProgress = computed(() => household.adventures[0]?.progress || 0)
const currentNarration = computed(() =>
  household.adventures[0]?.narration || 'Préparez-vous, les GnoMades partent explorer un nouveau savoir !'
)
const aiFeedback = ref('Je suis prêt à adapter la prochaine étape selon vos réponses.')

const handleAnswer = (answer: string) => {
  console.log('Réponse envoyée au backend', answer)
  // TODO: envoyer la réponse au backend pour adapter l'aventure
}

const speakNarration = () => {
  const config = useRuntimeConfig()
  if (!config.public.ttsEnabled || !process.client) return
  if (!('speechSynthesis' in window)) return
  const utterance = new SpeechSynthesisUtterance(currentNarration.value)
  utterance.lang = 'fr-FR'
  window.speechSynthesis.speak(utterance)
}
</script>
