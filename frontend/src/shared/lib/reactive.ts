import type { UnwrapRef } from 'vue'

export function makeReactive<T extends Record<string, any>>(name: string, value: T): UnwrapRef<T> {
  const stored = localStorage.getItem(name)
  const initial = stored ? JSON.parse(stored) : value

  const handler = {
    get(target: Record<string, any>, prop: string | symbol) {
      if (prop === 'value') return target._value
      return target[prop]
    },
    set(target: Record<string, any>, prop: string | symbol, newValue: any): boolean {
      if (prop === 'value') {
        target._value = newValue
        localStorage.setItem(name, JSON.stringify(newValue))
        return true
      }
      target[prop] = newValue
      return true
    }
  }

  const reactive = new Proxy({ _value: initial }, handler) as unknown as UnwrapRef<T>
  return reactive
}

export function useStore<T extends Record<string, any>>(
  name: string,
  initialState: T
): { state: UnwrapRef<T>; setState: (partial: Partial<T>) => void; destroy: () => void } {
  const stored = localStorage.getItem(name)
  const state: T = stored ? JSON.parse(stored) : initialState

  let listeners: (() => void)[] = []

  const setState = (partial: Partial<T>): void => {
    Object.assign(state, partial)
    localStorage.setItem(name, JSON.stringify(state))
    listeners.forEach((fn) => fn())
  }

  const subscribe = (fn: () => void): () => void => {
    listeners.push(fn)
    return () => {
      listeners = listeners.filter((f) => f !== fn)
    }
  }

  const destroy = (): void => {
    listeners = []
    localStorage.removeItem(name)
  }

  return {
    state: state as UnwrapRef<T>,
    setState,
    destroy
  }
}