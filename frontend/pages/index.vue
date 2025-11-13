<template>
  <section class="p-6 space-y-8">
    <div>
      <p class="text-sm text-white/70">{{ greeting }}</p>
      <h1 class="text-2xl font-bold">Hub familial</h1>
    </div>

    <HubActions />

    <div class="space-y-4">
      <div class="flex items-center justify-between">
        <h2 class="text-lg font-semibold">Aventures en cours</h2>
        <NuxtLink to="/adventures/create" class="text-accent text-sm">Nouvelle aventure</NuxtLink>
      </div>
      <div class="grid gap-4">
        <article
          v-for="adventure in adventures"
          :key="adventure.id"
          class="p-4 rounded-2xl bg-white/10 flex flex-col gap-2"
        >
          <div class="flex items-center justify-between">
            <div>
              <p class="uppercase text-xs tracking-wide text-white/60">{{ adventure.subject }}</p>
              <h3 class="text-xl font-semibold">{{ adventure.title }}</h3>
            </div>
            <span class="text-sm text-white/70">{{ adventure.progress }}%</span>
          </div>
          <div class="h-2 bg-white/10 rounded-full">
            <div class="h-full bg-accent rounded-full" :style="{ width: `${adventure.progress}%` }" />
          </div>
        </article>
        <p v-if="!adventures.length" class="text-white/60 text-sm">Aucune aventure pour l'instant.</p>
      </div>
    </div>

    <div>
      <h2 class="text-lg font-semibold mb-4">Explorateurs</h2>
      <div class="flex gap-4 overflow-auto">
        <div v-for="child in children" :key="child.id" class="min-w-[140px] bg-white/10 rounded-2xl p-4">
          <div :style="{ backgroundColor: child.avatarColor }" class="w-12 h-12 rounded-full mb-2" />
          <p class="font-semibold">{{ child.name }}</p>
          <p class="text-xs text-white/60">Cycle {{ child.cycle }}</p>
          <p class="text-xs text-white/60">{{ child.interests.join(', ') }}</p>
        </div>
        <p v-if="!children.length" class="text-white/60 text-sm">Ajoutez vos enfants dans les paramètres.</p>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
const household = useHouseholdStore()
const greeting = computed(() => household.greeting)
const adventures = computed(() => household.adventures)
const children = computed(() => household.children)
</script>
