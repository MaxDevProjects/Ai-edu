<template>
  <div class="bg-night text-white min-h-screen flex flex-col">
    <header class="p-4 border-b border-white/10 flex items-center justify-between">
      <NuxtLink to="/" class="text-lg font-semibold tracking-wide">Les GnoMades</NuxtLink>
      <nav class="flex gap-3 text-sm">
        <NuxtLink to="/journal" class="hover:text-accent">Journal</NuxtLink>
        <NuxtLink to="/adventures/create" class="hover:text-accent">Créer</NuxtLink>
        <NuxtLink to="/assistant" class="hover:text-accent">IA</NuxtLink>
      </nav>
    </header>
    <main class="flex-1 overflow-y-auto">
      <slot />
    </main>
  </div>
</template>
