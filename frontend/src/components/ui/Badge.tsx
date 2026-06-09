interface BadgeProps {
  label: string;
  variant?: 'tm' | 'fbref' | 'wiki' | 'gold' | 'default';
  className?: string;
}

const variantClasses: Record<string, string> = {
  tm: 'bg-blue-500/10 text-blue-400 border-blue-500/20',
  fbref: 'bg-green-500/10 text-green-400 border-green-500/20',
  wiki: 'bg-gray-500/10 text-gray-400 border-gray-500/20',
  gold: 'bg-gold-400/10 text-gold-400 border-gold-400/20',
  default: 'bg-white/5 text-white/50 border-white/10',
};

export default function Badge({ label, variant = 'default', className = '' }: BadgeProps) {
  return (
    <span className={`
      inline-flex items-center gap-1 px-2.5 py-1 rounded-md text-[11px] font-medium border
      ${variantClasses[variant]}
      ${className}
    `}>
      {label}
    </span>
  );
}
