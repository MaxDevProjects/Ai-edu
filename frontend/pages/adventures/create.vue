<template>
  <section class="p-6 space-y-6">
    <header>
      <p class="text-sm text-white/60">Assistant</p>
      <h1 class="text-2xl font-semibold">Créer une aventure</h1>
    </header>

    <ol class="flex gap-2 text-xs uppercase tracking-wide">
      <li v-for="(stepLabel, index) in steps" :key="stepLabel" class="flex items-center gap-1">
        <span :class="['w-6 h-6 rounded-full flex items-center justify-center border', currentStep === index ? 'bg-accent text-night border-accent' : 'border-white/30']">
          {{ index + 1 }}
        </span>
        {{ stepLabel }}
      </li>
    </ol>

    <form class="space-y-4" @submit.prevent="handleSubmit">
      <div v-if="currentStep === 0" class="space-y-2">
        <label class="text-sm text-white/70">Matière</label>
        <select v-model="form.subject" class="bg-night border border-white/20 rounded-lg p-3 w-full">
          <option disabled value="">Choisir…</option>
          <option v-for="subject in subjects" :key="subject" :value="subject">{{ subject }}</option>
        </select>
      </div>

      <div v-else-if="currentStep === 1" class="space-y-2">
        <label class="text-sm text-white/70">Thème</label>
        <input v-model="form.theme" type="text" placeholder="Ex: Les volcans" class="bg-night border border-white/20 rounded-lg p-3 w-full">
      </div>

      <div v-else-if="currentStep === 2" class="space-y-2">
        <label class="text-sm text-white/70">Enfants</label>
        <div class="grid gap-2">
          <label
            v-for="child in children"
            :key="child.id"
            class="flex items-center gap-2 bg-white/5 rounded-lg p-3"
          >
            <input v-model="form.childIds" :value="child.id" type="checkbox" class="accent-accent">
            <span>
              <p class="font-semibold">{{ child.name }}</p>
              <p class="text-xs text-white/60">Cycle {{ child.cycle }}</p>
            </span>
          </label>
        </div>
        <p v-if="!children.length" class="text-white/60 text-sm">Ajoutez des enfants pour personnaliser.</p>
      </div>

      <div v-else-if="currentStep === 3" class="grid gap-3">
        <label class="text-sm text-white/70">Durée</label>
        <input v-model.number="form.duration" type="number" min="10" step="5" class="bg-night border border-white/20 rounded-lg p-3 w-full" placeholder="minutes">
        <label class="text-sm text-white/70">Lieu</label>
        <select v-model="form.location" class="bg-night border border-white/20 rounded-lg p-3 w-full">
          <option value="interieur">Intérieur</option>
          <option value="exterieur">Extérieur</option>
        </select>
        <label class="text-sm text-white/70">Matériel</label>
        <textarea
          v-model="form.material"
          class="bg-night border border-white/20 rounded-lg p-3 w-full"
          rows="2"
          placeholder="Liste rapide"
        ></textarea>
      </div>

      <div v-else class="space-y-4">
        <p class="text-white/80">Résumé</p>
        <ul class="text-sm text-white/70 space-y-2">
          <li><strong>Matière :</strong> {{ form.subject }}</li>
          <li><strong>Thème :</strong> {{ form.theme }}</li>
          <li><strong>Enfants :</strong> {{ selectedChildren }}</li>
          <li><strong>Durée :</strong> {{ form.duration }} min</li>
          <li><strong>Lieu :</strong> {{ form.location }}</li>
        </ul>
        <p class="text-xs text-white/50">TODO: Appeler les microservices IA pour générer l'aventure.</p>
      </div>

      <div class="flex justify-between pt-4">
        <button type="button" :disabled="currentStep === 0" class="px-4 py-2 rounded-lg border border-white/20 disabled:opacity-30" @click="currentStep--">Retour</button>
        <button v-if="currentStep < steps.length - 1" type="button" class="px-4 py-2 bg-accent text-night rounded-lg" @click="currentStep++">
          Suivant
        </button>
        <button v-else type="submit" class="px-4 py-2 bg-accent text-night rounded-lg">Générer</button>
      </div>
    </form>
  </section>
</template>

<script setup lang="ts">
const steps = ['Matière', 'Thème', 'Enfants', 'Contexte', 'Validation']
const subjects = ['Maths', 'Français', 'Sciences', 'Histoire', 'Créativité']
const currentStep = ref(0)
const household = useHouseholdStore()
const children = computed(() => household.children)
const { request } = useApi()

const form = reactive({
  subject: '',
  theme: '',
  childIds: [] as string[],
  duration: 30,
  location: 'interieur',
  material: ''
})

const selectedChildren = computed(() =>
  form.childIds
    .map((id) => children.value.find((child) => child.id === id)?.name)
    .filter(Boolean)
    .join(', ')
)

const handleSubmit = async () => {
  try {
    // TODO: connecter aux endpoints /adventures/create et IA
    await request('/adventures/create', {
      method: 'POST',
      body: {
        subject: form.subject,
        theme: form.theme,
        child_ids: form.childIds,
        duration: form.duration,
        location: form.location,
        material: form.material
      }
    })
  } catch (error) {
    console.error(error)
  }
}
</script>
