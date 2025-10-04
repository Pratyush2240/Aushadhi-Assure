export default function Button({ 
  children, 
  className = '', 
  variant = 'primary', 
  size = 'md',
  isLoading = false,
  disabled = false,
  ...props 
}) {
  const baseClasses = 'inline-flex items-center justify-center font-medium transition-all duration-200 focus:outline-none focus:ring-2 focus:ring-offset-2 disabled:opacity-50 disabled:pointer-events-none'
  
  const variants = {
    primary: 'bg-gradient-to-r from-accent-500 to-accent-600 text-white shadow-soft hover:from-accent-600 hover:to-accent-700 hover:shadow-lg hover:-translate-y-0.5 focus:ring-accent-400/50 focus:ring-offset-white',
    secondary: 'bg-white/80 backdrop-blur-sm border border-stone-300 text-stone-700 shadow-soft hover:bg-white hover:border-stone-400 hover:shadow-lg hover:-translate-y-0.5 focus:ring-stone-400/50 focus:ring-offset-white',
    muted: 'bg-stone-100/80 backdrop-blur-sm text-stone-700 shadow-soft hover:bg-stone-200/80 hover:text-stone-800 hover:shadow-lg hover:-translate-y-0.5 focus:ring-stone-400/50 focus:ring-offset-white',
    ghost: 'text-stone-600 hover:bg-stone-100/60 hover:text-stone-800 focus:ring-stone-400/50 focus:ring-offset-white',
    danger: 'bg-gradient-to-r from-red-500 to-red-600 text-white shadow-soft hover:from-red-600 hover:to-red-700 hover:shadow-lg hover:-translate-y-0.5 focus:ring-red-400/50 focus:ring-offset-white'
  }
  
  const sizes = {
    sm: 'px-4 py-2 text-sm rounded-lg',
    md: 'px-6 py-3 text-sm rounded-xl',
    lg: 'px-8 py-4 text-base rounded-xl',
    xl: 'px-10 py-5 text-lg rounded-2xl'
  }
  
  const classes = `
    ${baseClasses}
    ${variants[variant] || variants.primary}
    ${sizes[size] || sizes.md}
    ${disabled || isLoading ? 'transform-none' : ''}
    ${className}
  `.trim().replace(/\s+/g, ' ')
  
  return (
    <button
      className={classes}
      disabled={disabled || isLoading}
      {...props}
    >
      {isLoading && (
        <svg className="animate-spin -ml-1 mr-2 h-4 w-4" fill="none" viewBox="0 0 24 24">
          <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
          <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
        </svg>
      )}
      {children}
    </button>
  )
}


