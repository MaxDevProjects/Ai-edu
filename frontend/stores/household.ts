import { defineStore } from 'pinia'

type MiniGame = {
  id: string
  type: 'quiz' | 'cloze' | 'mission' | 'match'
  prompt: string
  options?: string[]
  answer?: string | number
}

type Adventure = {
  id: string
  title: string
  subject: string
  theme: string
  progress: number
  miniGames: MiniGame[]
  narration?: string
  context?: Record<string, unknown>
}

type Child = {
  id: string
  name: string
  cycle: string
  interests: string[]
  avatarColor: string
}

export const useHouseholdStore = defineStore('household', {
  state: () => ({
    greeting: 'Bon après-midi explorateurs !',
    adventures: [] as Adventure[],
    children: [] as Child[],
    journal: [] as Array<{
      id: string
      title: string
      date: string
      emotions: string[]
      skills: string[]
      subject?: string
      children?: string[]
    }>
  }),
  actions: {
    setChildren(children: Child[]) {
      this.children = children
    },
    setAdventures(adventures: Adventure[]) {
      this.adventures = adventures
    },
    addJournalEntry(entry: {
      id: string
      title: string
      date: string
      emotions: string[]
      skills: string[]
      subject?: string
      children?: string[]
    }) {
      this.journal.unshift(entry)
    }
  },
  persist: true
})
