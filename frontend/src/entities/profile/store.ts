import { create } from 'zustand'
import { httpRequest } from '@/shared/api'
import type { Profile } from './index'

export interface ProfileState {
  profile: Profile | null
  isLoading: boolean
  setProfile: (profile: Profile) => void
  clearProfile: () => void
  fetchProfile: () => Promise<void>
}

export const useProfileStore = create<ProfileState>((set) => ({
  profile: null,
  isLoading: false,
  setProfile: (profile) => set({ profile, isLoading: false }),
  clearProfile: () => set({ profile: null }),

  fetchProfile: async () => {
    set({ isLoading: true })
    try {
      const response = await httpRequest<Profile>('/profile', { auth: true })
      set({ profile: response.data, isLoading: false })
    } catch (err) {
      console.error('Fetch profile error', err)
      set({ isLoading: false })
    }
  }
}))