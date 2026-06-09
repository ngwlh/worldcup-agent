import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import GlassCard from '../components/ui/GlassCard';
import PremiumInput from '../components/ui/PremiumInput';
import Skeleton from '../components/ui/Skeleton';
import MatchListPanel from '../components/home/MatchListPanel';
import MatchDetailPanel from '../components/home/MatchDetailPanel';
import PlayerComparisonPanel from '../components/home/PlayerComparisonPanel';
import { useHomepage } from '../hooks/useHomepage';

function AnimatedNumber({ value, suffix = '' }: { value: number | string; suffix?: string }) {
  return (
    <motion.span
      initial={{ opacity: 0, y: 8 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, ease: 'easeOut' }}
      className="tabular-nums"
    >
      {value}{suffix}
    </motion.span>
  );
}

function StatCard({ label, value, suffix = '', delay = 0 }: { label: string; value: number | string; suffix?: string; delay?: number }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, delay }}
      className="glass-premium p-3 md:p-4 text-center group"
    >
      <div className="font-tight text-xl md:text-2xl font-bold text-white/90 group-hover:text-gold-400 transition-colors duration-300">
        <AnimatedNumber value={value} suffix={suffix} />
      </div>
      <div className="text-[10px] text-white/25 mt-1 tracking-wider uppercase">{label}</div>
    </motion.div>
  );
}

export default function HomePage() {
  const [query, setQuery] = useState('');
  const nav = useNavigate();

  const {
    data,
    loading,
    error,
    deltas,
    selectedMatchId,
    selectedPlayers,
    selectMatch,
    addPlayer,
    removePlayer,
  } = useHomepage();

  const handleSend = () => {
    if (!query.trim()) return;
    nav(`/chat?q=${encodeURIComponent(query.trim())}`);
  };

  // Full-page loading
  if (loading) {
    return (
      <div className="max-w-7xl mx-auto px-3 md:px-6 pt-24 pb-16 space-y-6">
        <div className="text-center space-y-4">
          <Skeleton variant="text" className="w-64 h-10 mx-auto" />
          <Skeleton variant="text" className="w-80 h-5 mx-auto" />
          <Skeleton variant="card" className="h-12 mx-auto max-w-lg" />
        </div>
        <div className="grid grid-cols-5 gap-2">
          {Array.from({ length: 5 }).map((_, i) => (
            <Skeleton key={i} variant="card" className="h-16" />
          ))}
        </div>
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
          <Skeleton variant="card" className="h-[60vh] lg:col-span-1" />
          <Skeleton variant="card" className="h-[60vh] lg:col-span-2" />
        </div>
      </div>
    );
  }

  // Error state
  if (error && !data) {
    return (
      <div className="max-w-7xl mx-auto px-3 md:px-6 pt-24 pb-16">
        <div className="text-center">
          <motion.h1 
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className="font-tight text-4xl md:text-5xl font-extrabold mb-3"
          >
            <span className="gold-text">2026</span>
            <span className="text-white/90"> 世界杯</span>
          </motion.h1>
          <p className="text-red-400/50 text-sm mb-6">{error}</p>
          <button
            onClick={() => window.location.reload()}
            className="px-4 py-2 rounded-xl bg-white/[0.03] border border-white/[0.06] text-gold-400/60 hover:text-gold-400 hover:border-gold-400/20 text-xs transition-all"
          >
            重新加载
          </button>
        </div>
      </div>
    );
  }

  const { tournament, matches, players } = data || {};

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="max-w-7xl mx-auto px-3 md:px-6 pt-20 pb-16"
    >
      {/* Hero Section */}
      <motion.div 
        initial={{ opacity: 0, y: 16 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
        className="text-center mb-6"
      >
        <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-gold-400/5 border border-gold-400/10 mb-4">
          <span className="w-1.5 h-1.5 rounded-full bg-gold-400 animate-pulse" />
          <span className="text-[10px] text-gold-400/70 font-medium tracking-wide">FIFA WORLD CUP 2026</span>
        </div>

        <h1 className="font-tight text-4xl md:text-6xl font-extrabold mb-2 tracking-tight">
          <span className="gold-text">2026</span>
          <span className="text-white/90"> 世界杯</span>
        </h1>
        <p className="text-white/25 text-sm md:text-base mb-4">
          {tournament?.hosts || '美国 · 加拿大 · 墨西哥'} · {tournament?.dates || '2026年6月-7月'}
        </p>

        <div className="max-w-lg mx-auto">
          <PremiumInput
            value={query}
            onChange={setQuery}
            onSend={handleSend}
            placeholder="提问世界杯相关问题..."
          />
        </div>
      </motion.div>

      {/* Tournament Stats Bar */}
      {tournament && (
        <div className="grid grid-cols-5 gap-2 mb-6">
          <StatCard label="参赛队" value={tournament.teams || 48} delay={0} />
          <StatCard label="比赛" value={tournament.matches || 104} delay={0.05} />
          <StatCard label="场馆" value={tournament.venues || 16} delay={0.1} />
          <StatCard label="主办国" value="3" suffix="国" delay={0.15} />
          <StatCard label="冠军" value="?" delay={0.2} />
        </div>
      )}

      {/* Two-panel layout: Match List + Match Detail */}
      <motion.div 
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.2 }}
        className="grid grid-cols-1 lg:grid-cols-12 gap-4 mb-6"
      >
        {/* Left: Match List (~40%) */}
        <div className="lg:col-span-5 h-[62vh]">
          <MatchListPanel
            matches={matches || []}
            selectedId={selectedMatchId}
            onSelect={selectMatch}
            loading={false}
          />
        </div>

        {/* Right: Match Detail (~60%) */}
        <div className="lg:col-span-7 h-[62vh]">
          <MatchDetailPanel
            matchId={selectedMatchId}
            onClose={() => selectMatch(null)}
          />
        </div>
      </motion.div>

      {/* Bottom: Player Comparison */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.3 }}
      >
        <PlayerComparisonPanel
          availablePlayers={players || []}
          selectedPlayers={selectedPlayers}
          onAddPlayer={addPlayer}
          onRemovePlayer={removePlayer}
          deltas={deltas}
          loading={false}
        />
      </motion.div>
    </motion.div>
  );
}