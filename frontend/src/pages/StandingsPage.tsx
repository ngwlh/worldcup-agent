import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import GlassCard from '../components/ui/GlassCard';
import Badge from '../components/ui/Badge';
import { fetchGroups, fetchPlayers, fetchTeamHistory, fetchStandings2022 } from '../lib/api';
import type { GroupData, GroupStandings } from '../lib/types';

const CONFED_COLORS: Record<string, string> = {
  UEFA: 'bg-blue-500/15 text-blue-400',
  CONMEBOL: 'bg-green-500/15 text-green-400',
  CONCACAF: 'bg-orange-500/15 text-orange-400',
  CAF: 'bg-yellow-500/15 text-yellow-400',
  AFC: 'bg-red-500/15 text-red-400',
  OFC: 'bg-cyan-500/15 text-cyan-400',
};

export default function StandingsPage() {
  const [groups, setGroups] = useState<GroupData[]>([]);
  const [players, setPlayers] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [view, setView] = useState<'groups' | 'rankings' | 'confed' | 'standings2022'>('groups');
  const [expandedTeam, setExpandedTeam] = useState<string | null>(null);
  const [teamHistory, setTeamHistory] = useState<any>(null);
  const [loadingTeam, setLoadingTeam] = useState(false);
  const [standings2022, setStandings2022] = useState<GroupStandings[]>([]);
  const nav = useNavigate();

  useEffect(() => {
    Promise.all([fetchGroups(), fetchPlayers()]).then(([g, p]) => {
      setGroups(g.groups || []);
      setPlayers(p.players || []);
      setLoading(false);
    });
  }, []);

  useEffect(() => {
    if (view === 'standings2022' && standings2022.length === 0) {
      fetchStandings2022().then(r => setStandings2022(r.standings || [])).catch(() => {});
    }
  }, [view, standings2022.length]);

  const handleTeamClick = async (teamName: string) => {
    if (expandedTeam === teamName) { setExpandedTeam(null); return; }
    setExpandedTeam(teamName);
    setLoadingTeam(true);
    try {
      const d = await fetchTeamHistory(teamName);
      setTeamHistory(d);
    } catch { setTeamHistory(null); }
    finally { setLoadingTeam(false); }
  };

  // Build all-teams list sorted by FIFA rank
  const allTeams = groups.flatMap(g =>
    g.teams.map(t => ({ ...t, group: g.group }))
  ).sort((a, b) => a.rank - b.rank);

  // Confederation breakdown
  const confedStats: Record<string, { count: number; teams: typeof allTeams }> = {};
  allTeams.forEach(t => {
    if (!confedStats[t.conf]) confedStats[t.conf] = { count: 0, teams: [] };
    confedStats[t.conf].count++;
    confedStats[t.conf].teams.push(t);
  });

  // Players by team
  const playersByTeam: Record<string, any[]> = {};
  players.forEach((p: any) => {
    if (!playersByTeam[p.team]) playersByTeam[p.team] = [];
    playersByTeam[p.team].push(p);
  });

  if (loading) {
    return (
      <div className="max-w-5xl mx-auto px-4 pt-24 pb-16">
        <div className="flex flex-col items-center gap-4 py-20">
          <div className="w-10 h-10 border-2 border-gold-400/30 border-t-gold-400 rounded-full animate-spin" />
          <p className="text-white/20 text-sm">加载球队数据...</p>
        </div>
      </div>
    );
  }

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="max-w-6xl mx-auto px-3 md:px-6 pt-20 pb-16">
      <div className="text-center mb-6">
        <h1 className="font-tight text-3xl md:text-4xl font-extrabold mb-1">
          <span className="gold-text">2026</span><span className="text-white/60"> 分组与球队</span>
        </h1>
        <p className="text-white/30 text-sm">12个小组 · 48支球队 · FIFA排名 · 阵容预览</p>
      </div>

      {/* View tabs */}
      <div className="flex gap-2 mb-6 justify-center">
        {[
          { key: 'groups', label: '小组分布' },
          { key: 'rankings', label: 'FIFA排名' },
          { key: 'confed', label: '洲际分布' },
          { key: 'standings2022', label: '2022积分榜' },
        ].map(tab => (
          <button key={tab.key} onClick={() => setView(tab.key as any)}
            className={`px-4 py-2 rounded-xl text-xs font-medium transition-all ${
              view === tab.key
                ? 'bg-gold-400/10 text-gold-400 border border-gold-400/20'
                : 'text-white/25 hover:text-white/40 border border-white/5'
            }`}>
            {tab.label}
          </button>
        ))}
      </div>

      {/* GROUPS VIEW */}
      {view === 'groups' && (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-3 mb-10">
          {groups.map((g) => (
            <GlassCard key={g.group} className="p-3 overflow-hidden">
              <div className="flex items-center justify-between mb-2">
                <span className="text-sm font-bold text-white/40">{g.group}</span>
                <span className="text-[9px] text-white/10">{g.teams.map(t => t.conf).filter((v, i, a) => a.indexOf(v) === i).join(' / ')}</span>
              </div>
              <div className="space-y-1.5">
                {g.teams.map((t, i) => {
                  const teamPlayers = playersByTeam[t.name] || [];
                  return (
                    <div key={t.name}>
                      <div onClick={() => handleTeamClick(t.name)}
                        className={`flex items-center gap-2 py-1.5 px-2 rounded-lg cursor-pointer transition-all ${
                          expandedTeam === t.name ? 'bg-gold-400/5 border border-gold-400/15' : 'hover:bg-white/[0.03] border border-transparent'
                        }`}>
                        <span className="text-xs text-white/15 w-4">{i + 1}</span>
                        <span className="text-base flex-shrink-0">{t.flag}</span>
                        <div className="flex-1 min-w-0">
                          <div className="text-[11px] text-white/70 truncate">{t.name}</div>
                          <div className="text-[9px] text-white/15">{t.conf} · #{t.rank}</div>
                        </div>
                        <div className="flex items-center gap-1">
                          {teamPlayers.length > 0 && (
                            <span className="text-[9px] text-gold-400/40">{teamPlayers.length}球星</span>
                          )}
                          <Badge label={t.status} variant={t.status.includes('东道主') ? 'gold' : 'default'} />
                        </div>
                      </div>

                      {/* Expanded team detail */}
                      {expandedTeam === t.name && (
                        <motion.div initial={{ opacity: 0, height: 0 }} animate={{ opacity: 1, height: 'auto' }} className="mt-1 ml-7 p-2 rounded-lg bg-white/[0.02]">
                          {loadingTeam ? (
                            <div className="text-[10px] text-white/15 py-2 text-center">加载球队信息...</div>
                          ) : (
                            <>
                              {/* Team players */}
                              {teamPlayers.length > 0 && (
                                <div className="mb-2">
                                  <div className="text-[9px] text-white/20 mb-1">阵中球星</div>
                                  <div className="flex flex-wrap gap-1">
                                    {teamPlayers.map((p: any) => (
                                      <button key={p.name} onClick={() => nav(`/chat?q=${encodeURIComponent(p.name + ' 2026世界杯数据')}`)}
                                        className="text-[9px] px-1.5 py-0.5 rounded-md bg-gold-400/5 text-gold-400/60 hover:bg-gold-400/10 transition-colors">
                                        {p.flag} {p.name} · {p.position}
                                      </button>
                                    ))}
                                  </div>
                                </div>
                              )}
                              {/* Wikipedia summary */}
                              {teamHistory?.summary && (
                                <p className="text-[9px] text-white/30 leading-relaxed line-clamp-4">{teamHistory.summary.slice(0, 300)}</p>
                              )}
                              <button onClick={() => nav(`/chat?q=${encodeURIComponent(t.name + ' 2026世界杯阵容战术分析')}`)}
                                className="text-[9px] text-gold-400/40 hover:text-gold-400 mt-1.5 inline-block">
                                AI分析 {t.name} →
                              </button>
                            </>
                          )}
                        </motion.div>
                      )}
                    </div>
                  );
                })}
              </div>
            </GlassCard>
          ))}
        </div>
      )}

      {/* RANKINGS VIEW */}
      {view === 'rankings' && (
        <GlassCard className="p-4 mb-10">
          <h2 className="text-sm font-semibold text-white/40 mb-3">📊 FIFA 世界排名 (48队)</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-1">
            {allTeams.map((t, i) => (
              <div key={t.name}
                onClick={() => { setView('groups'); handleTeamClick(t.name); }}
                className="flex items-center gap-2 py-1.5 px-2 rounded-lg hover:bg-white/[0.02] cursor-pointer transition-colors">
                <span className="text-[10px] text-white/15 w-5 text-right flex-shrink-0">{i + 1}</span>
                <span className="text-sm flex-shrink-0">{t.flag}</span>
                <span className="text-[11px] text-white/60 truncate flex-1">{t.name}</span>
                <span className="text-[10px] text-white/15">{t.group}</span>
                <span className="text-[10px] text-gold-400/50 font-mono">#{t.rank}</span>
              </div>
            ))}
          </div>
        </GlassCard>
      )}

      {/* CONFED VIEW */}
      {view === 'confed' && (
        <div className="space-y-4 mb-10">
          {Object.entries(confedStats).sort(([, a], [, b]) => b.count - a.count).map(([conf, { count, teams }]) => (
            <GlassCard key={conf} className="p-4">
              <div className="flex items-center gap-2 mb-3">
                <span className={`text-[10px] px-2 py-0.5 rounded-md ${CONFED_COLORS[conf] || 'bg-white/5 text-white/30'}`}>{conf}</span>
                <span className="text-xs text-white/30">{count} 支球队</span>
                <div className="flex-1" />
                <span className="text-[9px] text-white/15">{Math.round(count / 48 * 100)}% of 48</span>
              </div>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-1.5">
                {teams.map(t => (
                  <div key={t.name} onClick={() => handleTeamClick(t.name)}
                    className="flex items-center gap-1.5 p-1.5 rounded-lg hover:bg-white/[0.02] cursor-pointer transition-colors">
                    <span className="text-sm">{t.flag}</span>
                    <span className="text-[10px] text-white/50 truncate">{t.name}</span>
                    <span className="text-[9px] text-white/15 ml-auto">#{t.rank}</span>
                  </div>
                ))}
              </div>
            </GlassCard>
          ))}
        </div>
      )}

      {/* STANDINGS 2022 VIEW */}
      {view === 'standings2022' && (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mb-10">
          {standings2022.length === 0 ? (
            <div className="col-span-full text-center py-12 text-white/20 text-sm">加载中...</div>
          ) : (
            standings2022.map(group => (
              <GlassCard key={group.group_name} className="p-4">
                <h3 className="text-sm font-bold text-gold-400 mb-3">{group.group_name} 组</h3>
                <table className="w-full text-xs">
                  <thead>
                    <tr className="text-white/20 border-b border-white/[0.05]">
                      <th className="text-left py-1 w-6">#</th>
                      <th className="text-left py-1">球队</th>
                      <th className="text-center py-1 w-8">P</th>
                      <th className="text-center py-1 w-8">W</th>
                      <th className="text-center py-1 w-8">D</th>
                      <th className="text-center py-1 w-8">L</th>
                      <th className="text-center py-1 w-10">GD</th>
                      <th className="text-center py-1 w-8 font-semibold">Pts</th>
                    </tr>
                  </thead>
                  <tbody>
                    {group.teams.map((t, i) => (
                      <tr key={t.team} className={`border-b border-white/[0.02] ${
                        i < 2 ? 'bg-green-400/[0.03]' : i === 2 ? 'bg-yellow-400/[0.02]' : ''
                      }`}>
                        <td className={`py-1.5 text-center font-mono ${
                          i < 2 ? 'text-green-400/70' : i === 2 ? 'text-yellow-400/70' : 'text-white/15'
                        }`}>{t.position}</td>
                        <td className="py-1.5">
                          <span className="mr-1">{t.flag}</span>
                          <span className="text-white/60">{t.team}</span>
                        </td>
                        <td className="text-center text-white/25">{t.played}</td>
                        <td className="text-center text-white/25">{t.won}</td>
                        <td className="text-center text-white/25">{t.drawn}</td>
                        <td className="text-center text-white/25">{t.lost}</td>
                        <td className={`text-center font-mono ${t.goal_diff >= 0 ? 'text-white/30' : 'text-red-400/50'}`}>
                          {t.goal_diff > 0 ? '+' : ''}{t.goal_diff}
                        </td>
                        <td className="text-center font-bold text-white/60">{t.points}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </GlassCard>
            ))
          )}
        </div>
      )}

      {/* Key Players section */}
      <GlassCard className="p-5">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-sm font-semibold text-white/40">🌟 全球焦点球星 (Top 20)</h2>
          <span className="text-[9px] text-white/15">数据来源: Transfermarkt + Wikipedia</span>
        </div>
        <div className="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-5 gap-3">
          {players.map((p, i) => (
            <motion.div key={p.name} initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: i * 0.03 }}
              className="text-center p-3 rounded-xl bg-white/[0.02] border border-white/[0.03] hover:border-gold-400/20 hover:bg-white/[0.04] transition-all cursor-pointer"
              onClick={() => nav(`/chat?q=${encodeURIComponent(p.name + ' 2026世界杯数据')}`)}>
              <div className="text-2xl mb-1">{p.flag}</div>
              <div className="text-sm font-semibold text-white/70">{p.name}</div>
              <div className="text-[10px] text-white/25">{p.position} · {p.age}岁</div>
              <div className="text-[10px] text-white/15">{p.team} · {p.club}</div>
              <div className="text-[10px] text-gold-400/60 mt-1 font-medium">{p.value}</div>
            </motion.div>
          ))}
        </div>
      </GlassCard>
    </motion.div>
  );
}
