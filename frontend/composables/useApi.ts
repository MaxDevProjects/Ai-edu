export const useApi = () => {
  const config = useRuntimeConfig()
  const baseURL = config.public.apiBase

  const request = async <T>(path: string, options: RequestInit = {}) => {
    const response = await $fetch<T>(path, {
      baseURL,
      ...options
    })
    return response
  }

  return { request }
}
