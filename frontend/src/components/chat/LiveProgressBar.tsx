import { motion, AnimatePresence } from 'framer-motion';
import type { ProgressData } from '../../lib/types';

const SOURCES = ['transfermarkt', 'fbref', 'wikipedia'];
const SOURCE_LABELS: Record<string, string> = {
  transfermarkt: 'Transfermarkt',
  fbref: 'FBref',
  wikipedia: 'Wikipedia',
};

interface LiveProgressBarProps {
  progress: ProgressData | null;
  visible: boolean;
}

export default function LiveProgressBar({ progress, visible }: LiveProgressBarProps) {
  return (
    <AnimatePresence>
      {visible && (
        <motion.div
          initial={{ opacity: 0, height: 0 }}
          animate={{ opacity: 1, height: 'auto' }}
          exit={{ opacity: 0, height: 0 }}
          className="overflow-hidden"
        >
          <div className="glass rounded-2xl px-5 py-3 mb-4">
            <div className="flex items-center gap-3 mb-2">
              <div className="flex gap-1.5">
                {[0, 1, 2].map((i) => (
                  <motion.div
                    key={i}
                    className="w-1.5 h-1.5 rounded-full bg-gold-400"
                    animate={{ opacity: [0.3, 1, 0.3] }}
                    transition={{ duration: 1, delay: i * 0.2, repeat: Infinity }}
                  />
                ))}
              </div>
              <span className="text-xs text-white/40">
                {progress?.step === 'analyzing' ? 'Generating analysis...' : `Crawling ${progress?.target || '...'}`}
              </span>
            </div>
            <div className="flex gap-2">
              {SOURCES.map((src) => {
                const isActive = progress?.source === src;
                const isDone = progress?.step === 'analyzing';
                return (
                  <div
                    key={src}
                    className={`
                      flex-1 h-1 rounded-full transition-all duration-500
                      ${isDone ? 'bg-gold-400/60' : isActive ? 'bg-gold-400 animate-pulse-gold' : 'bg-white/5'}
                    `}
                  />
                );
              })}
            </div>
            <div className="flex gap-2 mt-1.5">
              {SOURCES.map((src, i) => (
                <span
                  key={src}
                  className={`
                    flex-1 text-[10px] text-center transition-colors duration-300
                    ${progress?.step === 'analyzing' || progress?.source === src ? 'text-white/40' : 'text-white/10'}
                  `}
                >
                  {SOURCE_LABELS[src]}
                </span>
              ))}
            </div>
          </div>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
