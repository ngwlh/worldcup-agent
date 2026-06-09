import { useEffect, useState, useRef } from 'react';
import * as echarts from 'echarts';
import GlassCard from '../ui/GlassCard';
import Badge from '../ui/Badge';
import Skeleton from '../ui/Skeleton';
import { fetchMatchDetail, fetchMatchStats, fetchHeadToHead } from '../../lib/api';
import type { Match, MatchStatsData, HeadToHead } from '../../lib/types';

interface Props {
  matchId: string | null;
  onClose: () => void;
}

export default function MatchDetailPanel({ matchId, onClose }: Props) {
  const [match, setMatch] = useState<Match | null>(null);
  const [stats, setStats] = useState<MatchStatsData | null>(null);
  const [h2h, setH2h] = useState<HeadToHead | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const xgRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!matchId) return;
    setLoading(true);
    setError(null);
    Promise.all([
      fetchMatchDetail(matchId),
      fetchMatchStats(matchId).catch(() => null),
      fetchHeadToHead(matchId).catch(() => null),
    ])
      .then(([m, s, h]) => { setMatch(m); setStats(s); setH2h(h); })
      .catch(() => setError('加载比赛详情失败'))
      .finally(() => setLoading(false));
  }, [matchId]);

  // xG chart
  useEffect(() => {
    if (!stats?.xg_curve?.length || !xgRef.current || !match) return;
    const chart = echarts.init(xgRef.current, undefined, { devicePixelRatio: 2 });
    const minutes = stats.xg_curve.map((p) => p.minute);
    chart.setOption({
      backgroundColor: 'transparent',
      tooltip: { trigger: 'axis' },
      legend: { bottom: 0, textStyle: { color: '#fff6', fontSize: 10 }, data: [match.home_team, match.away_team] },
      grid: { left: 36, right: 12, top: 12, bottom: 28 },
      xAxis: { type: 'category', data: minutes, axisLabel: { color: '#fff4', fontSize: 9 }, axisLine: { lineStyle: { color: '#fff1' } } },
      yAxis: { type: 'value', name: 'xG', axisLabel: { color: '#fff4', fontSize: 9 }, splitLine: { lineStyle: { color: '#fff1' } } },
      series: [
        { name: match.home_team, type: 'line', data: stats.xg_curve.map((p) => p.home_xg), smooth: true, lineStyle: { color: '#D4AF37', width: 1.5 }, areaStyle: { color: 'rgba(212,175,55,0.1)' }, symbol: 'none' },
        { name: match.away_team, type: 'line', data: stats.xg_curve.map((p) => p.away_xg), smooth: true, lineStyle: { color: '#3B82F6', width: 1.5 }, areaStyle: { color: 'rgba(59,130,246,0.1)' }, symbol: 'none' },
      ],
    });
    chart.resize();
    const h = () => chart.resize();
    window.addEventListener('resize', h);
    return () => { window.removeEventListener('resize', h); chart.dispose(); };
  }, [stats, match]);

  // Empty: no match selected
  if (!matchId) {
    return (
      <GlassCard className="p-6 h-full flex items-center justify-center">
        <div className="text-center">
          <div className="text-3xl mb-2 opacity-20">⚽</div>
          <p className="text-white/15 text-xs">选择一场比赛查看详情</p>
        </div>
      </GlassCard>
    );
  }

  // Loading
  if (loading) {
    return (
      <GlassCard className="p-4 h-full space-y-3 overflow-y-auto">
        <Skeleton variant="card" className="h-24" />
        <Skeleton variant="card" className="h-16" />
        <Skeleton variant="card" className="h-20" />
        <Skeleton variant="chart" className="h-40" />
        <Skeleton variant="card" className="h-16" />
      </GlassCard>
    );
  }

  // Error
  if (error || !match) {
    return (
      <GlassCard className="p-6 h-full flex items-center justify-center">
        <div className="text-center">
          <p className="text-red-400/50 text-xs mb-2">{error || '加载失败'}</p>
          <button onClick={onClose} className="text-white/20 text-[10px] hover:text-white/40 transition-colors">关闭</button>
        </div>
      </GlassCard>
    );
  }

  const p = match.prediction;
  const isFinished = match.status === 'completed';
  const hasScore = match.home_score !== null && match.away_score !== null;

  return (
    <GlassCard className="p-4 h-full flex flex-col">
      {/* Header with close */}
      <div className="flex items-center justify-between mb-3 flex-shrink-0">
        <div className="flex items-center gap-2">
          <Badge label={match.stage || match.date?.slice(0, 10)} variant="gold" />
          {match.status && <Badge label={match.status} variant="default" />}
        </div>
        <button onClick={onClose} className="text-white/20 hover:text-white/40 text-xs transition-colors">✕</button>
      </div>

      <div className="overflow-y-auto flex-1 space-y-3 pr-0.5">
        {/* Team header */}
        <div className="flex items-center justify-center gap-4 text-center">
          <div className="flex flex-col items-center gap-1">
            <span className="text-3xl">{match.home_flag}</span>
            <span className="font-tight text-sm font-bold text-white/80">{match.home_team}</span>
          </div>
          <div className="flex-shrink-0">
            {hasScore ? (
              <div className="font-tight text-2xl font-extrabold gold-text tabular-nums">
                {match.home_score} - {match.away_score}
              </div>
            ) : (
              <span className="text-white/10 text-sm">VS</span>
            )}
            {p && (
              <div className="flex items-center gap-1.5 mt-0.5 text-[9px]">
                <span className="text-gold-400">{p.home_win_pct}%</span>
                <span className="text-white/15">{p.draw_pct}%</span>
                <span className="text-blue-400">{p.away_win_pct}%</span>
              </div>
            )}
          </div>
          <div className="flex flex-col items-center gap-1">
            <span className="text-3xl">{match.away_flag}</span>
            <span className="font-tight text-sm font-bold text-white/80">{match.away_team}</span>
          </div>
        </div>

        {/* Venue + Weather */}
        {match.venue && (
          <div className="text-center">
            <span className="text-[10px] text-white/25">{match.venue.name} · {match.venue.city}</span>
            {match.venue.weather && (
              <span className="text-[10px] text-white/15 ml-2">
                {match.venue.weather.temp_avg}°C · {match.venue.weather.humidity} · {match.venue.weather.rain_risk}
              </span>
            )}
          </div>
        )}

        {/* Prediction detail */}
        {p && (
          <div className="p-3 rounded-xl bg-white/[0.02] border border-white/[0.03]">
            <div className="text-[10px] text-white/25 mb-1.5">AI 预测</div>
            <div className="flex h-1.5 rounded-full overflow-hidden mb-1.5">
              <div className="bg-gold-400/60" style={{ width: `${p.home_win_pct}%` }} />
              <div className="bg-white/10" style={{ width: `${p.draw_pct}%` }} />
              <div className="bg-blue-500/40" style={{ width: `${p.away_win_pct}%` }} />
            </div>
            <div className="flex justify-between text-[9px]">
              <span className="text-gold-400/70">{match.home_team} {p.home_win_pct}%</span>
              <span className="text-white/25">平 {p.draw_pct}%</span>
              <span className="text-blue-400/70">{match.away_team} {p.away_win_pct}%</span>
            </div>
            {p.predicted_score && (
              <div className="text-[10px] text-white/20 mt-1">预测比分 {p.predicted_score} · {p.confidence}</div>
            )}
          </div>
        )}

        {/* Stats comparison */}
        {stats && (
          <div className="space-y-1.5">
            <div className="text-[10px] text-white/25">统计对比</div>
            {([
              ['控球率', stats.home.possession, stats.away.possession, '%'],
              ['射门', stats.home.shots_total, stats.away.shots_total, ''],
              ['射正', stats.home.shots_on_target, stats.away.shots_on_target, ''],
              ['角球', stats.home.corners, stats.away.corners, ''],
              ['犯规', stats.home.fouls, stats.away.fouls, ''],
            ] as const).map(([label, hv, av, unit]) => {
              const total = (hv || 0) + (av || 0) || 1;
              const hpct = Math.round(((hv || 0) / total) * 100);
              return (
                <div key={label} className="flex items-center gap-2">
                  <span className="text-[9px] text-white/25 w-7 text-right tabular-nums">{hv}{unit}</span>
                  <div className="flex-1 h-1 rounded-full bg-white/[0.03] overflow-hidden flex">
                    <div className="bg-gold-400/50 h-full transition-all" style={{ width: `${hpct}%` }} />
                    <div className="bg-blue-500/30 h-full transition-all" style={{ width: `${100 - hpct}%` }} />
                  </div>
                  <span className="text-[9px] text-white/25 w-7 tabular-nums">{av}{unit}</span>
                </div>
              );
            })}
          </div>
        )}

        {/* xG curve */}
        {stats?.xg_curve?.length ? (
          <div>
            <div className="text-[10px] text-white/25 mb-1">xG 走势</div>
            <div ref={xgRef} className="h-40 w-full" />
          </div>
        ) : null}

        {/* Timeline */}
        {stats?.timeline?.length ? (
          <div>
            <div className="text-[10px] text-white/25 mb-1.5">比赛事件</div>
            <div className="space-y-1">
              {stats.timeline.slice(0, 5).map((e, i) => (
                <div key={i} className="flex items-center gap-2 text-[10px]">
                  <span className="text-white/15 w-6 text-right tabular-nums">{e.minute}&apos;</span>
                  <span className={e.team === match.home_team ? 'text-gold-400/60' : 'text-blue-400/60'}>{e.player}</span>
                  <span className="text-white/25">{e.event_type}</span>
                </div>
              ))}
            </div>
          </div>
        ) : null}

        {/* H2H */}
        {h2h && (
          <div>
            <div className="text-[10px] text-white/25 mb-1.5">历史交锋</div>
            <div className="grid grid-cols-4 gap-1.5 text-center">
              {([
                ['总场次', h2h.total_matches],
                ['胜', h2h.team_a_wins, match.home_team],
                ['平', h2h.draws],
                ['胜', h2h.team_b_wins, match.away_team],
              ] as const).map(([label, val, team]) => (
                <div key={label} className="p-2 rounded-lg bg-white/[0.02]">
                  <div className="text-sm font-bold text-white/60">{val ?? '-'}</div>
                  <div className="text-[8px] text-white/20">{team ? `${label} (${team})` : label}</div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Lineup preview */}
        {(match.home_lineup || match.away_lineup) && (
          <div className="grid grid-cols-2 gap-3">
            {([match.home_lineup, match.away_lineup] as const).map((lineup, i) =>
              lineup ? (
                <div key={i}>
                  <div className="text-[10px] text-white/20 mb-1">
                    {i === 0 ? match.home_team : match.away_team} · {lineup.formation}
                  </div>
                  <div className="space-y-0.5">
                    {lineup.starting_xi.slice(0, 6).map((p) => (
                      <div key={p.name} className="text-[9px] text-white/40 flex justify-between">
                        <span>{p.name}</span>
                        <span className="text-white/15">{p.number}</span>
                      </div>
                    ))}
                    {lineup.starting_xi.length > 6 && (
                      <div className="text-[9px] text-white/10">+{lineup.starting_xi.length - 6} 人</div>
                    )}
                  </div>
                </div>
              ) : null
            )}
          </div>
        )}

        {/* Key battle */}
        {p?.key_battle && (
          <p className="text-[10px] text-white/15 italic">关键对决: {p.key_battle}</p>
        )}

        {/* Key absence */}
        {[match.home_lineup?.key_absence, match.away_lineup?.key_absence].some(Boolean) && (
          <div className="text-[9px] text-red-400/40">
            {[match.home_lineup?.key_absence, match.away_lineup?.key_absence].filter(Boolean).join(' · ')}
          </div>
        )}
      </div>
    </GlassCard>
  );
}
