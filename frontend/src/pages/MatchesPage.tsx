import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import GlassCard from '../components/ui/GlassCard';
import Badge from '../components/ui/Badge';
import Skeleton from '../components/ui/Skeleton';
import { fetchMatches } from '../lib/api';
import type { Match } from '../lib/types';

const STAGES_ORDER = [
  'A组','B组','C组','D组','E组','F组','G组','H组','I组','J组','K组','L组',
  '1/16决赛','1/8决赛','1/4决赛','半决赛','季军赛','决赛',
];

const STATUS_CONFIG: Record<string, { label: string; className: string; dot?: boolean }> = {
  live: { label: '直播中', className: 'status-live', dot: true },
  finished: { label: '已结束', className: 'status-draw' },
  scheduled: { label: '未开始', className: 'bg-white/[0.02] text-white/20 border border-white/[0.04]' },
};

function StatusBadge({ status }: { status: string }) {
  const config = STATUS_CONFIG[status] || STATUS_CONFIG.scheduled;
  return (
    <span className={`inline-flex items-center gap-1 px-1.5 py-0.5 rounded text-[9px] font-medium ${config.className}`}>
      {config.dot && <span className="w-1 h-1 rounded-full bg-current animate-pulse" />}
      {config.label}
    </span>
  );
}

export default function MatchesPage() {
  const [matches, setMatches] = useState<Match[]>([]);
  const [activeStage, setActiveStage] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchMatches().then((d) => { setMatches(d.matches || []); setLoading(false); });
  }, []);

  const grouped: Record<string, Match[]> = {};
  for (const m of matches) {
    if (activeStage && !m.stage.includes(activeStage)) continue;
    (grouped[m.stage] = grouped[m.stage] || []).push(m);
  }

  const stageKeys = activeStage ? [activeStage] : STAGES_ORDER.filter((s) => grouped[s]);

  if (loading) return (
    <div className="max-w-5xl mx-auto px-4 md:px-6 pt-20 pb-16">
      <div className="text-center mb-10">
        <Skeleton variant="text" className="w-64 h-10 mx-auto" />
        <Skeleton variant="text" className="w-48 h-4 mx-auto mt-3" />
      </div>
      <div className="flex flex-wrap justify-center gap-1.5 mb-8">
        {Array.from({ length: 8 }).map((_, i) => (
          <Skeleton key={i} variant="text" className="w-12 h-6 rounded-md" />
        ))}
      </div>
      <div className="space-y-2">
        {[...Array(6)].map((_, i) => <Skeleton key={i} variant="card" className="h-18" />)}
      </div>
    </div>
  );

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="max-w-5xl mx-auto px-4 md:px-6 pt-20 pb-16">
      {/* Header */}
      <motion.div 
        initial={{ opacity: 0, y: 12 }}
        animate={{ opacity: 1, y: 0 }}
        className="text-center mb-10"
      >
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-gold-400/5 border border-gold-400/10 mb-4">
          <span className="text-[10px] text-gold-400/70 font-medium tracking-wide">2026 FIFA WORLD CUP</span>
        </div>
        <h1 className="font-tight text-3xl md:text-4xl font-bold mb-3">
          <span className="gold-text">赛程</span>
          <span className="text-white/50"> 中心</span>
        </h1>
        <p className="text-white/25 text-sm">6月11日 – 7月19日 · 104场比赛 · 48支球队</p>
      </motion.div>

      {/* Stage Filter */}
      <div className="flex flex-wrap justify-center gap-1.5 mb-8">
        <button onClick={() => setActiveStage('')}
          className={`px-3 py-1.5 rounded-lg text-[11px] font-medium transition-all duration-200 ${
            !activeStage 
              ? 'bg-gold-400/10 text-gold-400 border border-gold-400/20 shadow-glow-sm' 
              : 'text-white/25 hover:text-white/50 border border-transparent hover:bg-white/[0.02]'}`}>
          全部
        </button>
        {STAGES_ORDER.map((s) => (
          <button key={s} onClick={() => setActiveStage(s)}
            className={`px-3 py-1.5 rounded-lg text-[11px] font-medium transition-all duration-200 ${
              activeStage === s 
                ? 'bg-gold-400/10 text-gold-400 border border-gold-400/20 shadow-glow-sm' 
                : 'text-white/25 hover:text-white/50 border border-transparent hover:bg-white/[0.02]'}`}>
            {s}
          </button>
        ))}
      </div>

      {/* Match List */}
      {stageKeys.map((stage, stageIdx) => (
        <motion.div 
          key={stage} 
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: stageIdx * 0.05 }}
          className="mb-8"
        >
          <div className="flex items-center gap-3 mb-3">
            <h2 className="text-sm font-bold text-white/30 uppercase tracking-wider">{stage}</h2>
            <div className="flex-1 h-px bg-gradient-to-r from-white/[0.06] to-transparent" />
            <span className="text-[10px] text-white/15">{grouped[stage].length} 场</span>
          </div>
          <div className="space-y-2">
            {grouped[stage].map((m, matchIdx) => (
              <motion.div 
                key={m.match_id} 
                initial={{ opacity: 0, y: 8 }} 
                animate={{ opacity: 1, y: 0 }} 
                transition={{ duration: 0.3, delay: matchIdx * 0.03 }}
              >
                <Link to={`/match/${m.match_id}`}>
                  <GlassCard glowOnHover className="p-3 md:p-4 match-card group">
                    <div className="flex items-center gap-2 md:gap-4">
                      {/* Date + Status */}
                      <div className="flex flex-col items-start gap-1 w-16 flex-shrink-0">
                        <span className="text-[10px] text-white/30 font-medium tabular-nums">{m.date?.slice(5)}</span>
                        <StatusBadge status={m.status} />
                      </div>

                      {/* Teams & Score */}
                      <div className="flex items-center gap-2 flex-1 min-w-0">
                        <div className="flex items-center gap-1.5 flex-1 justify-end min-w-0">
                          <span className="text-xs md:text-sm text-white/80 truncate font-medium group-hover:text-white transition-colors">{m.home_team}</span>
                          <span className="text-base md:text-lg">{m.home_flag}</span>
                        </div>

                        {/* Score or VS */}
                        <div className="flex-shrink-0 mx-1 min-w-[52px] text-center">
                          {m.home_score !== null && m.away_score !== null ? (
                            <span className={`font-bold text-sm md:text-base tabular-nums ${m.status === 'live' ? 'text-gold-400' : 'text-white/70'}`}>
                              {m.home_score} - {m.away_score}
                            </span>
                          ) : (
                            <span className="text-white/10 font-bold text-xs px-2">VS</span>
                          )}
                        </div>

                        <div className="flex items-center gap-1.5 flex-1 min-w-0">
                          <span className="text-base md:text-lg">{m.away_flag}</span>
                          <span className="text-xs md:text-sm text-white/80 truncate font-medium group-hover:text-white transition-colors">{m.away_team}</span>
                        </div>
                      </div>

                      {/* Venue Info */}
                      <div className="hidden sm:flex items-center gap-2 flex-shrink-0">
                        {m.venue?.weather && (
                          <span className="text-[10px] text-white/20 tabular-nums" title={m.venue.weather.impact}>
                            {m.venue.weather.temp_avg}°C
                          </span>
                        )}
                        <Badge label={m.venue?.city || m.venue_id} variant="default" />
                      </div>
                    </div>
                  </GlassCard>
                </Link>
              </motion.div>
            ))}
          </div>
        </motion.div>
      ))}

      {/* Empty State */}
      {stageKeys.length === 0 && !loading && (
        <motion.div 
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          className="text-center py-20"
        >
          <div className="w-20 h-20 mx-auto mb-6 rounded-3xl glass flex items-center justify-center text-3xl opacity-30">
            📅
          </div>
          <h3 className="text-white/20 font-medium mb-2">赛程即将公布</h3>
          <p className="text-white/10 text-sm">104场比赛将于2026年6月11日展开</p>
        </motion.div>
      )}
    </motion.div>
  );
}