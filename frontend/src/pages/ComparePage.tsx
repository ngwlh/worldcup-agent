import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import GlassCard from '../components/ui/GlassCard';
import TeamCompare from '../components/player/TeamCompare';
import { fetchTeamComparison, fetchGroups } from '../lib/api';
import type { TeamComparison, GroupData } from '../lib/types';

export default function ComparePage() {
  const [groups, setGroups] = useState<GroupData[]>([]);
  const [teamA, setTeamA] = useState('');
  const [teamB, setTeamB] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [data, setData] = useState<TeamComparison | null>(null);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchGroups().then(r => setGroups(r.groups || [])).catch(() => {});
  }, []);

  const allTeams = groups.flatMap(g => g.teams).sort((a, b) => a.rank - b.rank);

  const handleCompare = async () => {
    if (!teamA || !teamB || isLoading) return;
    if (teamA === teamB) { setError('请选择两支不同的球队'); return; }
    setError('');
    setIsLoading(true);
    setData(null);
    try {
      const result = await fetchTeamComparison(teamA, teamB);
      setData(result);
    } catch {
      setError('获取对比数据失败，请重试');
    }
    setIsLoading(false);
  };

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="max-w-4xl mx-auto px-6 pt-24 pb-16">
      <div className="text-center mb-10">
        <h1 className="font-tight text-3xl font-bold mb-2">
          <span className="gold-text">球队</span>
          <span className="text-white/60"> 对比</span>
        </h1>
        <p className="text-white/30 text-sm">选择两支国家队，按进攻位 / 防守位 / 守门员分组对比</p>
      </div>

      {/* Team selectors */}
      <div className="flex flex-col md:flex-row gap-4 mb-8 max-w-2xl mx-auto items-center">
        <select
          value={teamA}
          onChange={e => setTeamA(e.target.value)}
          className="flex-1 px-4 py-3 rounded-xl glass bg-white/5 text-white border border-white/10 focus:border-gold-400/50 outline-none transition-all"
        >
          <option value="" className="bg-[#12121A]">选择球队 A</option>
          {allTeams.map(t => (
            <option key={t.name} value={t.name} className="bg-[#12121A]">{t.flag} {t.name} (FIFA #{t.rank})</option>
          ))}
        </select>
        <div className="text-gold-400 font-bold text-xl">VS</div>
        <select
          value={teamB}
          onChange={e => setTeamB(e.target.value)}
          className="flex-1 px-4 py-3 rounded-xl glass bg-white/5 text-white border border-white/10 focus:border-gold-400/50 outline-none transition-all"
        >
          <option value="" className="bg-[#12121A]">选择球队 B</option>
          {allTeams.map(t => (
            <option key={t.name} value={t.name} className="bg-[#12121A]">{t.flag} {t.name} (FIFA #{t.rank})</option>
          ))}
        </select>
        <button
          onClick={handleCompare}
          disabled={!teamA || !teamB || isLoading}
          className="px-6 py-3 rounded-xl bg-gold-400/20 text-gold-400 border border-gold-400/30 hover:bg-gold-400/30 disabled:opacity-30 transition-all font-medium"
        >
          {isLoading ? '对比中...' : '开始对比'}
        </button>
      </div>

      {error && (
        <GlassCard className="p-4 text-center text-red-400">{error}</GlassCard>
      )}

      <TeamCompare data={data} isLoading={isLoading} />

      {!isLoading && !data && !error && (
        <div className="text-center py-16">
          <div className="w-16 h-16 mx-auto mb-4 rounded-2xl bg-white/5 border border-white/5 flex items-center justify-center text-2xl opacity-20">
            ⚽
          </div>
          <p className="text-white/15 text-sm">选择两支球队开始对比</p>
        </div>
      )}
    </motion.div>
  );
}
