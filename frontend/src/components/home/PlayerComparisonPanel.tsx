import { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import GlassCard from '../ui/GlassCard';
import Skeleton from '../ui/Skeleton';
import RadarChart from '../player/RadarChart';
import ChangeIndicatorBadge from './ChangeIndicatorBadge';
import { fetchPlayerComparison } from '../../lib/api';
import { label } from '../../lib/labels';
import type { HomepagePlayer, PlayerCompareData, HomepageDeltas } from '../../lib/types';

interface Props {
  availablePlayers: HomepagePlayer[];
  selectedPlayers: string[];
  onAddPlayer: (name: string) => void;
  onRemovePlayer: (name: string) => void;
  deltas: HomepageDeltas | null;
  loading: boolean;
}

function findDelta(name: string, deltas: HomepageDeltas | null) {
  if (!deltas?.changes) return null;
  const change = deltas.changes.find(
    (d) => d.type === 'player_value' && d.name === name
  );
  if (!change) return null;
  return { old: change.old, new: change.new };
}

export default function PlayerComparisonPanel({
  availablePlayers,
  selectedPlayers,
  onAddPlayer,
  onRemovePlayer,
  deltas,
  loading,
}: Props) {
  const [compareData, setCompareData] = useState<PlayerCompareData | null>(null);
  const [comparing, setComparing] = useState(false);

  const selectedData = selectedPlayers
    .map((name) => availablePlayers.find((p) => p.name === name))
    .filter(Boolean) as HomepagePlayer[];

  // Fetch comparison when 2 players selected
  useEffect(() => {
    if (selectedPlayers.length !== 2) {
      setCompareData(null);
      return;
    }
    setComparing(true);
    fetchPlayerComparison(selectedPlayers[0], selectedPlayers[1])
      .then(setCompareData)
      .catch(() => {})
      .finally(() => setComparing(false));
  }, [selectedPlayers]);

  // Loading
  if (loading) {
    return (
      <GlassCard className="p-4">
        <h2 className="text-sm font-semibold text-white/40 mb-3">球员对比</h2>
        <div className="flex gap-3 overflow-x-auto pb-2">
          {Array.from({ length: 6 }).map((_, i) => (
            <Skeleton key={i} variant="card" className="h-20 w-24 flex-shrink-0" />
          ))}
        </div>
      </GlassCard>
    );
  }

  return (
    <GlassCard className="p-4">
      <h2 className="text-sm font-semibold text-white/40 mb-3">球员对比</h2>

      {/* Selection state */}
      {selectedPlayers.length < 2 && (
        <>
          {/* Selected cards */}
          <div className="flex gap-3 mb-4 flex-wrap">
            {selectedData.map((p) => (
              <motion.div
                key={p.name}
                initial={{ scale: 0 }}
                animate={{ scale: 1 }}
                className="flex items-center gap-2 px-3 py-2 rounded-xl bg-gold-400/5 border border-gold-400/20"
              >
                <span className="text-lg">{p.flag}</span>
                <div>
                  <div className="text-xs text-white/70 font-medium">{p.name}</div>
                  <div className="text-[9px] text-white/25">{p.position} · {p.value}</div>
                </div>
                <button
                  onClick={() => onRemovePlayer(p.name)}
                  className="text-white/15 hover:text-white/40 text-xs ml-1 transition-colors"
                >
                  ✕
                </button>
              </motion.div>
            ))}
          </div>

          {/* Selection prompt */}
          {selectedPlayers.length === 0 && (
            <p className="text-[10px] text-white/15 mb-3">点击球员卡片加入对比（最多2人）</p>
          )}
          {selectedPlayers.length === 1 && (
            <p className="text-[10px] text-white/15 mb-3">再选一名球员进行对比</p>
          )}

          {/* Player grid */}
          <div className="flex gap-2 overflow-x-auto pb-2 -mx-2 px-2">
            {availablePlayers
              .filter((p) => !selectedPlayers.includes(p.name))
              .map((p) => {
                const delta = findDelta(p.name, deltas);
                const disabled = selectedPlayers.length >= 2;

                return (
                  <motion.button
                    key={p.name}
                    whileTap={{ scale: 0.95 }}
                    onClick={() => !disabled && onAddPlayer(p.name)}
                    disabled={disabled}
                    className={`flex-shrink-0 w-20 p-2 rounded-xl text-center transition-all border ${
                      disabled
                        ? 'opacity-30 cursor-not-allowed border-transparent'
                        : delta
                          ? 'bg-green-500/5 border-green-500/15 hover:border-green-500/30 cursor-pointer'
                          : 'bg-white/[0.02] border-white/[0.03] hover:border-gold-400/15 cursor-pointer'
                    }`}
                  >
                    <span className="text-xl block mb-0.5">{p.flag}</span>
                    <div className="text-[10px] text-white/60 truncate">{p.name}</div>
                    <div className="text-[9px] text-white/20 mt-0.5">{p.club || p.value}</div>
                    {delta && (
                      <div className={`text-[8px] mt-0.5 ${
                        delta.new > delta.old ? 'text-green-400' : 'text-red-400'
                      }`}>
                        {delta.new > delta.old ? '↑' : '↓'}
                      </div>
                    )}
                  </motion.button>
                );
              })}
            {availablePlayers.filter((p) => !selectedPlayers.includes(p.name)).length === 0 && (
              <p className="text-white/10 text-xs py-4 w-full text-center">暂无更多球员</p>
            )}
          </div>
        </>
      )}

      {/* 2 players selected: comparison view */}
      {selectedPlayers.length === 2 && (
        <div>
          {/* Selected player cards */}
          <div className="flex items-center justify-center gap-4 mb-4">
            {selectedData.map((p, i) => {
              const delta = findDelta(p.name, deltas);
              const color = i === 0 ? 'gold' : 'blue';
              return (
                <motion.div
                  key={p.name}
                  initial={{ x: i === 0 ? -20 : 20, opacity: 0 }}
                  animate={{ x: 0, opacity: 1 }}
                  className={`flex items-center gap-3 px-4 py-3 rounded-xl border ${
                    color === 'gold'
                      ? 'bg-gold-400/5 border-gold-400/15'
                      : 'bg-blue-500/5 border-blue-500/15'
                  }`}
                >
                  <span className="text-2xl">{p.flag}</span>
                  <div>
                    <div className="flex items-center gap-1">
                      <span className="text-sm text-white/80 font-bold">{p.name}</span>
                      <ChangeIndicatorBadge delta={delta} />
                    </div>
                    <div className="text-[9px] text-white/25">{p.position}{p.height ? ` · ${p.height}` : ''} · {p.club} · {p.age}岁</div>
                    <div className="text-[10px] text-white/40 mt-0.5">{p.value}</div>
                  </div>
                  <button
                    onClick={() => onRemovePlayer(p.name)}
                    className="text-white/15 hover:text-white/40 text-xs transition-colors ml-2"
                  >
                    ✕
                  </button>
                </motion.div>
              );
            })}
          </div>

          {/* Radar chart */}
          {comparing ? (
            <Skeleton variant="chart" className="h-64 mb-4" />
          ) : compareData?.radar_data ? (
            <div className="mb-4">
              <RadarChart data={compareData.radar_data} />
            </div>
          ) : (
            <p className="text-white/10 text-xs text-center py-12 mb-4">暂无对比数据</p>
          )}

          {/* Side-by-side stat table */}
          {compareData && (
            <div className="overflow-x-auto">
              <table className="w-full text-[10px]">
                <thead>
                  <tr className="text-white/15 border-b border-white/[0.03]">
                    <th className="text-left py-1.5 font-normal">指标</th>
                    <th className="text-right py-1.5 font-normal text-gold-400/70">{compareData.player_a.name}</th>
                    <th className="text-right py-1.5 font-normal text-blue-400/70">{compareData.player_b.name}</th>
                  </tr>
                </thead>
                <tbody>
                  {compareData.player_a.stats &&
                    Object.entries(compareData.player_a.stats as Record<string, number>).map(
                      ([key, aVal]) => {
                        const bVal = compareData.player_b.stats?.[key] as number | undefined;
                        const aBetter = bVal !== undefined && aVal > bVal;
                        const bBetter = bVal !== undefined && bVal > aVal;
                        return (
                          <tr key={key} className="border-b border-white/[0.01]">
                            <td className="py-1.5 text-white/25">{label(key)}</td>
                            <td className={`py-1.5 text-right tabular-nums ${
                              aBetter ? 'text-gold-400' : 'text-white/45'
                            }`}>
                              {typeof aVal === 'number' ? (Number.isInteger(aVal) ? aVal : aVal.toFixed(1)) : String(aVal)}
                            </td>
                            <td className={`py-1.5 text-right tabular-nums ${
                              bBetter ? 'text-blue-400' : 'text-white/45'
                            }`}>
                              {bVal !== undefined
                                ? (Number.isInteger(bVal) ? bVal : bVal.toFixed(1))
                                : '-'}
                            </td>
                          </tr>
                        );
                      }
                    )}
                </tbody>
              </table>
            </div>
          )}

          {/* Clear selection */}
          <button
            onClick={() => selectedPlayers.forEach((n) => onRemovePlayer(n))}
            className="text-[10px] text-white/15 hover:text-white/30 transition-colors mt-3"
          >
            清除对比
          </button>
        </div>
      )}

      {/* Empty: no players available */}
      {!loading && availablePlayers.length === 0 && (
        <p className="text-white/15 text-xs text-center py-8">
          球员数据加载中，稍后自动刷新
        </p>
      )}
    </GlassCard>
  );
}
