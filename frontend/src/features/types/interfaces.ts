import type { ButtonVariant } from './types'

export interface ButtonProps {
  label?: string
  onClick?: () => void
  variant?: ButtonVariant
  disabled?: boolean
}