<template>
  <section class="p-6 space-y-6">
    <header>
      <p class="text-sm text-white/60">Récapitulatif</p>
      <h1 class="text-2xl font-semibold">Aventure terminée</h1>
    </header>

    <form class="space-y-4">
      <div>
        <label class="text-sm text-white/70">Émotions</label>
        <div class="flex gap-2 mt-2">
          <button
            v-for="emotion in emotions"
            :key="emotion"
            type="button"
            class="px-3 py-2 rounded-full border border-white/20"
            @click="toggleEmotion(emotion)"
          >
            {{ emotion }}
          </button>
        </div>
      </div>
      <div>
        <label class="text-sm text-white/70">Compétences travaillées</label>
        <input v-model="skills" type="text" placeholder="Ex: résolution de problèmes" class="bg-night border border-white/20 rounded-lg p-3 w-full">
      </div>
      <div>
        <label class="text-sm text-white/70">Notes / Photos</label>
        <textarea
          v-model="notes"
          rows="3"
          class="bg-night border border-white/20 rounded-lg p-3 w-full"
          placeholder="Souvenirs de l'activité"
        ></textarea>
        <p class="text-xs text-white/50 mt-2">TODO: uploader les médias dans MinIO.</p>
      </div>
      <button type="button" class="w-full bg-accent text-night rounded-lg py-3" @click="saveToJournal">
        Enregistrer dans le journal
      </button>
    </form>
  </section>
</template>

<script setup lang="ts">
const household = useHouseholdStore()
const emotions = ['😀', '🤔', '😮', '💪', '🧠']
const selectedEmotions = ref<string[]>([])
const skills = ref('')
const notes = ref('')
const randomId = () => (globalThis.crypto?.randomUUID?.() ?? Math.random().toString(36).slice(2, 10))

const toggleEmotion = (emotion: string) => {
  if (selectedEmotions.value.includes(emotion)) {
    selectedEmotions.value = selectedEmotions.value.filter((e) => e !== emotion)
  } else {
    selectedEmotions.value.push(emotion)
  }
}

const saveToJournal = () => {
  household.addJournalEntry({
    id: randomId(),
    title: household.adventures[0]?.title || 'Aventure mystère',
    date: new Date().toISOString(),
    emotions: selectedEmotions.value,
    skills: skills.value.split(',').map((item) => item.trim()).filter(Boolean),
    subject: household.adventures[0]?.subject,
    children: household.adventures[0]?.context?.children || []
  })
}
</script>
