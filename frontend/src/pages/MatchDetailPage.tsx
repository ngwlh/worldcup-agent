import { useEffect, useState, useRef } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import * as echarts from 'echarts';
import GlassCard from '../components/ui/GlassCard';
import Badge from '../components/ui/Badge';
import Skeleton from '../components/ui/Skeleton';
import { fetchMatchDetail, fetchMatchStats, fetchHeadToHead } from '../lib/api';
import type { Match, LineupPlayer, MatchStatsData, HeadToHead } from '../lib/types';

export default function MatchDetailPage() {
  const { id } = useParams<{ id: string }>();
  const nav = useNavigate();
  const [match, setMatch] = useState<Match | null>(null);
  const [stats, setStats] = useState<MatchStatsData | null>(null);
  const [h2h, setH2h] = useState<HeadToHead | null>(null);
  const [loading, setLoading] = useState(true);
  const xgChartRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!id) return;
    Promise.all([
      fetchMatchDetail(id),
      fetchMatchStats(id).catch(() => null),
      fetchHeadToHead(id).catch(() => null),
    ])
      .then(([m, s, h]) => { setMatch(m); setStats(s); setH2h(h); })
      .catch(() => nav('/matches'))
      .finally(() => setLoading(false));
  }, [id, nav]);

  useEffect(() => {
    if (!stats?.xg_curve?.length || !xgChartRef.current) return;
    const chart = echarts.init(xgChartRef.current, undefined, { devicePixelRatio: 2 });
    const minutes = stats.xg_curve.map((p: any) => p.minute);
    const homeXg = stats.xg_curve.map((p: any) => p.home_xg);
    const awayXg = stats.xg_curve.map((p: any) => p.away_xg);

    chart.setOption({
      backgroundColor: 'transparent',
      tooltip: { trigger: 'axis' },
      legend: { bottom: 0, textStyle: { color: '#fff', fontSize: 10 }, data: [match?.home_team || '主队', match?.away_team || '客队'] },
      grid: { left: 40, right: 20, top: 20, bottom: 30 },
      xAxis: { type: 'category', data: minutes, axisLabel: { color: '#fff6', fontSize: 10 }, axisLine: { lineStyle: { color: '#fff1' } } },
      yAxis: { type: 'value', name: 'xG', axisLabel: { color: '#fff6', fontSize: 10 }, splitLine: { lineStyle: { color: '#fff1' } } },
      series: [
        { name: match?.home_team || '主队', type: 'line', data: homeXg, smooth: true, lineStyle: { color: '#D4AF37' }, areaStyle: { color: 'rgba(212,175,55,0.15)' }, symbol: 'none' },
        { name: match?.away_team || '客队', type: 'line', data: awayXg, smooth: true, lineStyle: { color: '#3B82F6' }, areaStyle: { color: 'rgba(59,130,246,0.15)' }, symbol: 'none' },
      ],
    });
    chart.resize();
    const handleResize = () => chart.resize();
    window.addEventListener('resize', handleResize);
    return () => { window.removeEventListener('resize', handleResize); chart.dispose(); };
  }, [stats, match]);

  if (loading) return (
    <div className="max-w-4xl mx-auto px-4 md:px-6 pt-20 pb-16 space-y-4">
      <Skeleton variant="card" className="h-40" />
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Skeleton variant="card" className="h-32" />
        <Skeleton variant="card" className="h-32 md:col-span-2" />
      </div>
      <Skeleton variant="chart" className="h-64" />
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <Skeleton variant="card" className="h-48" />
        <Skeleton variant="card" className="h-48" />
      </div>
    </div>
  );

  if (!match) return null;

  const p = match.prediction;

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="max-w-4xl mx-auto px-4 md:px-6 pt-20 pb-16">
      <button onClick={() => nav(-1)} className="text-white/25 hover:text-white/50 text-sm mb-6 transition-colors">← 返回</button>

      {/* Header */}
      <GlassCard className="p-6 md:p-8 mb-6 text-center">
        <div className="flex items-center justify-center gap-2 mb-2">
          <Badge label={match.stage} variant="gold" />
          <Badge label={match.date} variant="default" />
          {match.status === 'live' ? <Badge label="LIVE" variant="gold" /> :
           match.status === 'finished' ? <Badge label="FT" variant="default" /> :
           <Badge label="即将开始" variant="default" />}
        </div>
        <div className="text-xs text-white/20 mb-4">{match.venue?.name}</div>

        <div className="flex items-center justify-center gap-4 md:gap-10">
          <div className="flex flex-col items-center gap-1.5">
            <span className="text-4xl md:text-5xl">{match.home_flag}</span>
            <span className="font-tight text-base md:text-lg font-semibold text-white/80">{match.home_team}</span>
            {match.home_score !== null && <span className="text-3xl font-bold gold-text">{match.home_score}</span>}
          </div>
          <div className="text-center">
            <div className="font-tight text-4xl md:text-5xl font-extrabold gold-text">VS</div>
            <span className="text-[10px] text-white/20">预测</span>
          </div>
          <div className="flex flex-col items-center gap-1.5">
            <span className="text-4xl md:text-5xl">{match.away_flag}</span>
            <span className="font-tight text-base md:text-lg font-semibold text-white/80">{match.away_team}</span>
            {match.away_score !== null && <span className="text-3xl font-bold gold-text">{match.away_score}</span>}
          </div>
        </div>
      </GlassCard>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
        {/* Weather */}
        {match.venue?.weather && (
          <GlassCard className="p-4">
            <h3 className="text-xs text-white/25 uppercase tracking-wider mb-2">🌤️ 天气影响</h3>
            <div className="text-sm text-white/60 space-y-1">
              <p>🌡 平均 {match.venue.weather.temp_avg}°C</p>
              <p>💧 湿度 {match.venue.weather.humidity}</p>
              <p>🌧 降雨 {match.venue.weather.rain_risk}风险</p>
              <p className="text-xs text-white/35 mt-1 leading-relaxed">{match.venue.weather.impact}</p>
            </div>
            <div className="text-[10px] text-white/15 mt-2">
              {match.venue.city}, {match.venue.country} · {match.venue.capacity?.toLocaleString()}座
            </div>
          </GlassCard>
        )}

        {/* Prediction */}
        {p && (
          <GlassCard className="p-4 md:col-span-2">
            <h3 className="text-xs text-white/25 uppercase tracking-wider mb-3">🤖 AI 预测</h3>
            <div className="flex items-center gap-4 mb-3">
              <div className="flex-1 text-center">
                <div className="text-lg font-bold text-white/70">{match.home_team}</div>
                <div className="text-2xl font-extrabold gold-text">{p.home_win_pct}%</div>
              </div>
              <div className="text-center">
                <div className="text-white/15 text-xs">平局</div>
                <div className="text-lg text-white/30">{p.draw_pct}%</div>
              </div>
              <div className="flex-1 text-center">
                <div className="text-lg font-bold text-white/70">{match.away_team}</div>
                <div className="text-2xl font-extrabold text-white/60">{p.away_win_pct}%</div>
              </div>
            </div>
            <div className="flex h-2 rounded-full overflow-hidden mb-2">
              <div className="bg-gold-400/70 transition-all" style={{ width: `${p.home_win_pct}%` }} />
              <div className="bg-white/10 transition-all" style={{ width: `${p.draw_pct}%` }} />
              <div className="bg-white/25 transition-all" style={{ width: `${p.away_win_pct}%` }} />
            </div>
            <div className="flex justify-between text-[10px] text-white/20 mt-3">
              <span>预测比分: {p.predicted_score}</span>
              <span>{p.confidence}</span>
            </div>
            <div className="text-xs text-gold-400/80 mt-2">⚔️ {p.key_battle}</div>
            <div className="text-[9px] text-white/15 mt-2">基于 FIFA 排名、历史交锋和近期状态综合计算</div>
          </GlassCard>
        )}
      </div>

      {/* Team Stats Comparison */}
      {stats && !stats.message && (
        <GlassCard className="p-4 mb-6">
          <h3 className="text-xs text-white/25 uppercase tracking-wider mb-4">📊 比赛统计</h3>
          <div className="space-y-3">
            {[
              { label: '控球率', h: stats.home?.possession, a: stats.away?.possession, unit: '%' },
              { label: '射门', h: stats.home?.shots_total, a: stats.away?.shots_total, unit: '' },
              { label: '射正', h: stats.home?.shots_on_target, a: stats.away?.shots_on_target, unit: '' },
              { label: '角球', h: stats.home?.corners, a: stats.away?.corners, unit: '' },
              { label: '犯规', h: stats.home?.fouls, a: stats.away?.fouls, unit: '' },
              { label: '黄牌', h: stats.home?.yellow_cards, a: stats.away?.yellow_cards, unit: '' },
            ].map(row => {
              const total = (row.h || 0) + (row.a || 0);
              const hPct = total > 0 ? Math.round(((row.h || 0) / total) * 100) : 50;
              return (
                <div key={row.label}>
                  <div className="flex justify-between text-xs text-white/40 mb-1">
                    <span>{row.h}{row.unit}</span>
                    <span className="text-white/60">{row.label}</span>
                    <span>{row.a}{row.unit}</span>
                  </div>
                  <div className="flex h-1.5 rounded-full overflow-hidden">
                    <div className="bg-gold-400/70" style={{ width: `${hPct}%` }} />
                    <div className="bg-blue-400/70" style={{ width: `${100 - hPct}%` }} />
                  </div>
                </div>
              );
            })}
          </div>
        </GlassCard>
      )}

      {/* Match Timeline & xG Chart */}
      {stats?.timeline && stats.timeline.length > 0 && (
        <GlassCard className="p-4 mb-6">
          <h3 className="text-xs text-white/25 uppercase tracking-wider mb-3">⏱️ 比赛事件</h3>
          <div className="space-y-2 max-h-48 overflow-y-auto">
            {stats.timeline.map((evt, i) => (
              <div key={i} className="flex items-center gap-3 text-xs py-1 border-b border-white/[0.03]">
                <span className="w-8 text-gold-400/80 font-mono text-right">{evt.minute}&apos;</span>
                <span className={`w-1.5 h-1.5 rounded-full ${evt.team === 'home' ? 'bg-gold-400' : 'bg-blue-400'}`} />
                <span className="text-white/60">{evt.player}</span>
                <span className="text-white/20 ml-auto">{evt.event_type === 'goal' ? '⚽' : evt.event_type === 'card' ? '🟨' : '🔄'}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      )}

      {/* xG Chart */}
      {stats?.xg_curve && stats.xg_curve.length > 0 && (
        <GlassCard className="p-4 mb-6">
          <h3 className="text-xs text-white/25 uppercase tracking-wider mb-3">📈 xG 走势</h3>
          <div ref={xgChartRef} className="w-full h-64" />
        </GlassCard>
      )}

      {/* Head to Head */}
      {h2h && h2h.total_matches > 0 && (
        <GlassCard className="p-4 mb-6">
          <h3 className="text-xs text-white/25 uppercase tracking-wider mb-3">🤝 历史交锋</h3>
          <div className="grid grid-cols-4 gap-2 mb-4">
            <div className="text-center p-2 rounded-lg bg-white/[0.03]">
              <div className="text-2xl font-bold gold-text">{h2h.total_matches}</div>
              <div className="text-[10px] text-white/30">总交锋</div>
            </div>
            <div className="text-center p-2 rounded-lg bg-white/[0.03]">
              <div className="text-2xl font-bold text-white/70">{h2h.team_a_wins}</div>
              <div className="text-[10px] text-white/30">{h2h.team_a}胜</div>
            </div>
            <div className="text-center p-2 rounded-lg bg-white/[0.03]">
              <div className="text-2xl font-bold text-white/40">{h2h.draws}</div>
              <div className="text-[10px] text-white/30">平局</div>
            </div>
            <div className="text-center p-2 rounded-lg bg-white/[0.03]">
              <div className="text-2xl font-bold text-white/70">{h2h.team_b_wins}</div>
              <div className="text-[10px] text-white/30">{h2h.team_b}胜</div>
            </div>
          </div>
          {h2h.recent_matches?.map((m, i) => (
            <div key={i} className="flex items-center justify-between text-xs py-2 border-b border-white/[0.03]">
              <span className="text-white/20">{m.year}</span>
              <span className="text-white/50">{m.home_team} vs {m.away_team}</span>
              <span className="text-white/30">{m.score}</span>
              <span className="text-white/15">{m.stage}</span>
            </div>
          ))}
        </GlassCard>
      )}

      {/* Lineups */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <LineupCard team={match.home_team} flag={match.home_flag} lineup={match.home_lineup} />
        <LineupCard team={match.away_team} flag={match.away_flag} lineup={match.away_lineup} />
      </div>
    </motion.div>
  );
}

function LineupCard({ team, flag, lineup }: { team: string; flag: string; lineup?: any }) {
  if (!lineup || !lineup.starting_xi?.length) {
    return (
      <GlassCard className="p-4">
        <div className="flex items-center gap-2 mb-2">
          <span className="text-lg">{flag}</span>
          <span className="text-sm font-semibold text-white/50">{team}</span>
        </div>
        <div className="text-white/15 text-xs py-6 text-center">
          阵容待公布 — 预计近期公布首发名单
        </div>
        {lineup?.coach && (
          <div className="text-[10px] text-white/15 text-center">主教练: {lineup.coach}</div>
        )}
      </GlassCard>
    );
  }

  return (
    <GlassCard className="p-4">
      <div className="flex items-center gap-2 mb-2">
        <span className="text-lg">{flag}</span>
        <span className="text-sm font-semibold text-white/70">{team}</span>
        <Badge label={lineup.formation} variant="gold" />
      </div>
      <div className="text-[10px] text-white/20 mb-3">主教练: {lineup.coach}</div>
      <div className="space-y-1">
        {lineup.starting_xi.map((p: LineupPlayer) => (
          <Link
            key={p.number}
            to={`/player/${encodeURIComponent(p.name)}`}
            className="flex items-center gap-2 text-xs py-0.5 hover:bg-white/[0.03] rounded px-1 transition-colors group"
          >
            <span className="w-5 text-center text-[10px] text-gold-400/70 font-mono">{p.number}</span>
            <span className="text-white/60 group-hover:text-gold-400/80 transition-colors">{p.name}</span>
            <span className="text-white/12 text-[9px] ml-auto">{p.position}</span>
          </Link>
        ))}
      </div>
      {lineup.key_absence && (
        <div className="text-[10px] text-red-400/50 mt-3 pt-2 border-t border-white/[0.03]">
          缺阵: {lineup.key_absence}
        </div>
      )}
    </GlassCard>
  );
}
