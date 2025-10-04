export default function Card({ 
  children, 
  className = '', 
  variant = 'default',
  hover = true,
  ...props 
}) {
  const variants = {
    default: 'card-surface',
    elevated: 'card-surface-elevated',
    glass: 'glass-effect rounded-2xl shadow-soft',
    minimal: 'bg-white/60 backdrop-blur-sm rounded-xl border border-stone-200/40'
  }
  
  const hoverClasses = hover ? 'group cursor-pointer' : ''
  
  return (
    <div 
      className={`${variants[variant] || variants.default} ${hoverClasses} ${className}`}
      {...props}
    >
      {children}
    </div>
  )
}


