<template>
  <section class="p-6 space-y-6">
    <header>
      <p class="text-sm text-white/60">Souvenirs</p>
      <h1 class="text-2xl font-semibold">Journal du foyer</h1>
    </header>

    <div class="bg-white/5 rounded-3xl p-6 space-y-4">
      <header class="flex flex-wrap gap-2 items-center justify-between">
        <div class="flex gap-2">
          <select v-model="filters.childId" class="bg-night border border-white/20 rounded-lg p-2 text-sm">
            <option value="">Tous les enfants</option>
            <option v-for="child in children" :key="child.id" :value="child.id">{{ child.name }}</option>
          </select>
          <select v-model="filters.subject" class="bg-night border border-white/20 rounded-lg p-2 text-sm">
            <option value="">Toutes les matières</option>
            <option v-for="subject in subjects" :key="subject" :value="subject">{{ subject }}</option>
          </select>
        </div>
        <button class="px-3 py-2 bg-accent text-night rounded-lg text-sm">Exporter PDF (MVP)</button>
      </header>

      <div class="space-y-4 max-h-[60vh] overflow-y-auto pr-2">
        <article v-for="entry in filteredJournal" :key="entry.id" class="p-4 bg-white/5 rounded-2xl">
          <div class="flex items-center justify-between">
            <div>
              <p class="text-sm text-white/60">{{ formatDate(entry.date) }}</p>
              <h2 class="text-lg font-semibold">{{ entry.title }}</h2>
            </div>
            <div class="flex gap-1 text-2xl">{{ entry.emotions.join(' ') }}</div>
          </div>
          <p class="text-xs text-white/60 mt-2">Compétences : {{ entry.skills.join(', ') }}</p>
        </article>
        <p v-if="!filteredJournal.length" class="text-white/60 text-sm">Aucune entrée pour ces filtres.</p>
      </div>
    </div>

    <div class="bg-white/5 rounded-3xl p-6">
      <p class="text-sm text-white/60">Roue des compétences (placeholder)</p>
      <div class="h-40 flex items-center justify-center text-white/40 text-sm">TODO: visualisation radar</div>
    </div>
  </section>
</template>

<script setup lang="ts">
const household = useHouseholdStore()
const children = computed(() => household.children)
const subjects = ['Maths', 'Français', 'Sciences', 'Histoire', 'Créativité']
const filters = reactive({ childId: '', subject: '' })

const filteredJournal = computed(() =>
  household.journal.filter((entry) => {
    const matchesChild = filters.childId ? entry.children?.includes(filters.childId) : true
    const matchesSubject = filters.subject ? entry.subject === filters.subject : true
    return matchesChild && matchesSubject
  })
)

const formatDate = (value: string) => new Date(value).toLocaleDateString('fr-FR', { weekday: 'short', day: 'numeric', month: 'short' })
</script>
