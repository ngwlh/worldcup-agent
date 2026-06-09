import { useState } from 'react';
import { motion } from 'framer-motion';
import GlassCard from '../ui/GlassCard';
import Badge from '../ui/Badge';
import Skeleton from '../ui/Skeleton';
import type { HomepageMatch } from '../../lib/types';

const STAGE_LABELS: Record<string, string> = {
  group: '小组赛', knockout: '淘汰赛', quarter: '1/4决赛',
  semi: '半决赛', final: '决赛', third_place: '三四名决赛',
};

interface Props {
  matches: HomepageMatch[];
  selectedId: string | null;
  onSelect: (id: string) => void;
  loading: boolean;
}

function groupByDate(matches: HomepageMatch[]): Map<string, HomepageMatch[]> {
  const map = new Map<string, HomepageMatch[]>();
  for (const m of matches) {
    const date = m.date?.slice(0, 10) || '待定';
    if (!map.has(date)) map.set(date, []);
    map.get(date)!.push(m);
  }
  return map;
}

export default function MatchListPanel({ matches, selectedId, onSelect, loading }: Props) {
  const [filter, setFilter] = useState<'all' | 'group' | 'knockout'>('all');

  const filtered = matches.filter((m) => {
    if (filter === 'all') return true;
    if (filter === 'group') return m.stage?.toLowerCase().includes('group');
    return !m.stage?.toLowerCase().includes('group');
  });

  const grouped = groupByDate(filtered);

  if (loading) {
    return (
      <GlassCard className="p-4 h-full">
        <div className="h-5 w-24 shimmer-bg rounded mb-3" />
        <div className="space-y-2">
          {Array.from({ length: 5 }).map((_, i) => (
            <Skeleton key={i} variant="card" className="h-16" />
          ))}
        </div>
      </GlassCard>
    );
  }

  if (!filtered.length) {
    return (
      <GlassCard className="p-4 h-full">
        <h2 className="text-sm font-semibold text-white/40 mb-3">赛程</h2>
        <p className="text-white/15 text-xs text-center py-12">赛程即将公布</p>
      </GlassCard>
    );
  }

  return (
    <GlassCard className="p-4 h-full flex flex-col">
      <div className="flex items-center justify-between mb-3 flex-shrink-0">
        <h2 className="text-sm font-semibold text-white/40">赛程</h2>
        <span className="text-[10px] text-white/15">{filtered.length} 场</span>
      </div>

      {/* Filter tabs */}
      <div className="flex gap-1 mb-3 flex-shrink-0">
        {([
          ['all', '全部'],
          ['group', '小组赛'],
          ['knockout', '淘汰赛'],
        ] as const).map(([key, label]) => (
          <button
            key={key}
            onClick={() => setFilter(key)}
            className={`text-[10px] px-2.5 py-1 rounded-md transition-all ${
              filter === key
                ? 'bg-gold-400/10 text-gold-400 border border-gold-400/20'
                : 'text-white/25 border border-transparent hover:text-white/40'
            }`}
          >
            {label}
          </button>
        ))}
      </div>

      {/* Match list */}
      <div className="overflow-y-auto flex-1 -mx-2 px-2 space-y-4">
        {Array.from(grouped.entries()).map(([date, dayMatches]) => (
          <div key={date}>
            <div className="text-[10px] text-white/15 mb-1.5 px-1">{date}</div>
            <div className="space-y-1">
              {dayMatches.map((m) => {
                const isSelected = m.match_id === selectedId;
                const stageLabel = STAGE_LABELS[m.stage?.toLowerCase()] || m.stage;

                return (
                  <motion.div
                    key={m.match_id}
                    whileTap={{ scale: 0.98 }}
                    onClick={() => onSelect(m.match_id)}
                    className={`p-2.5 rounded-xl cursor-pointer transition-all border ${
                      isSelected
                        ? 'bg-gold-400/5 border-gold-400/20'
                        : 'bg-white/[0.02] border-transparent hover:border-white/[0.04]'
                    }`}
                  >
                    <div className="flex items-center gap-2">
                      <div className="flex items-center gap-1.5 flex-1 justify-end min-w-0">
                        <span className="text-xs text-white/70 truncate">{m.home_team}</span>
                        <span className="text-base">{m.home_flag}</span>
                      </div>
                      <div className="text-center flex-shrink-0">
                        {m.home_score !== null && m.away_score !== null ? (
                          <span className="text-sm font-bold text-white/70 tabular-nums">
                            {m.home_score}-{m.away_score}
                          </span>
                        ) : (
                          <span className="text-white/10 text-[10px]">VS</span>
                        )}
                      </div>
                      <div className="flex items-center gap-1.5 flex-1 min-w-0">
                        <span className="text-base">{m.away_flag}</span>
                        <span className="text-xs text-white/70 truncate">{m.away_team}</span>
                      </div>
                    </div>
                    <div className="flex items-center justify-between mt-1.5">
                      <div className="flex items-center gap-1.5">
                        {stageLabel && <Badge label={stageLabel} variant="default" />}
                      </div>
                      {m.prediction && (
                        <span className="text-[9px] text-white/15">
                          {m.prediction.home_win_pct}%–{m.prediction.draw_pct}–{m.prediction.away_win_pct}%
                        </span>
                      )}
                    </div>
                  </motion.div>
                );
              })}
            </div>
          </div>
        ))}
      </div>
    </GlassCard>
  );
}


