import { motion } from 'framer-motion';
import GlassCard from '../ui/GlassCard';
import Badge from '../ui/Badge';
import AnimatedCounter from '../ui/AnimatedCounter';
import { label } from '../../lib/labels';
import type { PlayerStandard } from '../../lib/types';

interface PlayerCardProps {
  player: PlayerStandard;
  index?: number;
}

export default function PlayerCard({ player, index = 0 }: PlayerCardProps) {
  const meta = player.meta || {};
  const wc = player.worldcup || {};
  const value = (player as any).value || player.market?.value || '';

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.08, duration: 0.35 }}
    >
      <GlassCard hover3D glowOnHover className="p-4">
        {/* Header */}
        <div className="flex items-start justify-between mb-3">
          <div className="flex items-center gap-2.5">
            <span className="text-2xl">{meta.flag || '⚽'}</span>
            <div className="min-w-0">
              <h3 className="font-semibold text-sm text-white/85 truncate">
                {meta.name}
                {meta.number && <span className="text-white/15 ml-1 text-[10px]">#{meta.number}</span>}
              </h3>
              <p className="text-[10px] text-white/30 truncate">
                {meta.nationality || ''}{meta.height ? ` · ${meta.height}` : ''}
              </p>
            </div>
          </div>
          <Badge label={meta.position || ''} variant="gold" />
        </div>

        {/* Stats grid */}
        <div className="grid grid-cols-3 gap-2">
          <StatItem label="进球" value={wc.goals || 0} />
          <StatItem label="助攻" value={wc.assists || 0} />
          <StatItem label="出场" value={wc.appearances || 0} />
          {wc.rating && <StatItem label="评分" value={wc.rating} decimals={2} />}
          {(wc.xG !== null && wc.xG !== undefined) && <StatItem label="xG" value={wc.xG} decimals={1} />}
          {value && <StatItem label="身价" value={value} isText />}
        </div>

        {/* Club + sources */}
        <div className="flex items-center justify-between mt-2.5 pt-2 border-t border-white/[0.03]">
          <span className="text-[9px] text-white/20">{meta.club || ''}</span>
          <div className="flex gap-1">
            {(player.source || []).map(src => (
              <Badge key={src} label={src} variant="default" />
            ))}
          </div>
        </div>
      </GlassCard>
    </motion.div>
  );
}

function StatItem({
  label: lbl, value, decimals = 0, isText = false,
}: {
  label: string; value: string | number; decimals?: number; isText?: boolean;
}) {
  return (
    <div className="text-center">
      <div className="text-[9px] text-white/20 uppercase tracking-wider mb-0.5">{lbl}</div>
      {isText ? (
        <span className="text-xs font-semibold text-gold-400/80">{value}</span>
      ) : (
        <AnimatedCounter
          value={typeof value === 'number' ? value : parseFloat(value as string) || 0}
          duration={0.4} className="text-xs font-semibold text-gold-400/90"
        />
      )}
    </div>
  );
}
