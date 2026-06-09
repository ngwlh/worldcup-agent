import { motion, AnimatePresence } from 'framer-motion';

interface Props {
  delta: { old: string; new: string } | null;
  className?: string;
}

export default function ChangeIndicatorBadge({ delta, className = '' }: Props) {
  if (!delta || delta.old === delta.new) return null;
  const isUp = delta.new > delta.old;

  return (
    <AnimatePresence>
      <motion.span
        initial={{ scale: 0, opacity: 0 }}
        animate={{ scale: 1, opacity: 1 }}
        exit={{ scale: 0, opacity: 0 }}
        className={`inline-flex items-center gap-0.5 text-[10px] font-medium ml-1 ${className} ${
          isUp ? 'text-green-400' : 'text-red-400'
        }`}
      >
        <span className={isUp ? 'text-green-400' : 'text-red-400'}>
          {isUp ? '↑' : '↓'}
        </span>
        <span className="text-white/20 line-through text-[9px]">{delta.old}</span>
        <span className={isUp ? 'text-green-400' : 'text-red-400'}>{delta.new}</span>
      </motion.span>
    </AnimatePresence>
  );
}
