import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import GlassCard from '../components/ui/GlassCard';
import Badge from '../components/ui/Badge';
import Skeleton from '../components/ui/Skeleton';
import { fetchPredictions } from '../lib/api';
import type { Match, Prediction } from '../lib/types';

export default function PredictionsPage() {
  const [predictions, setPredictions] = useState<(Match & { prediction: Prediction })[]>([]);
  const [loading, setLoading] = useState(true);
  const nav = useNavigate();

  useEffect(() => {
    fetchPredictions().then((d) => {
      setPredictions((d.predictions || []).slice(0, 20));
      setLoading(false);
    });
  }, []);

  if (loading) return (
    <div className="max-w-4xl mx-auto px-4 md:px-6 pt-20 pb-16">
      <div className="text-center mb-8">
        <Skeleton variant="text" className="w-48 h-8 mx-auto" />
        <Skeleton variant="text" className="w-72 h-4 mx-auto mt-2" />
      </div>
      <div className="space-y-3">
        {[...Array(8)].map((_, i) => <Skeleton key={i} variant="card" className="h-24" />)}
      </div>
    </div>
  );

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="max-w-4xl mx-auto px-4 md:px-6 pt-20 pb-16">
      <div className="text-center mb-8">
        <h1 className="font-tight text-3xl font-bold mb-2">
          <span className="gold-text">AI</span><span className="text-white/60"> 比赛预测</span>
        </h1>
        <p className="text-white/30 text-sm">基于FIFA排名 · 近期状态 · 历史交锋 · 天气因素</p>
      </div>

      <div className="space-y-3">
        {predictions.length === 0 && !loading && (
          <div className="text-center py-16">
            <div className="w-16 h-16 mx-auto mb-4 rounded-2xl bg-white/5 border border-white/5 flex items-center justify-center text-2xl opacity-20">🤖</div>
            <p className="text-white/15 text-sm">AI预测模型正在加载数据，即将为您展示比赛预测</p>
          </div>
        )}
        {predictions.map((m) => {
          const p = m.prediction;
          return (
            <GlassCard key={m.match_id} glowOnHover className="p-4 cursor-pointer" onClick={() => nav(`/match/${m.match_id}`)}>
              <div className="flex items-center gap-3 mb-3">
                <Badge label={m.stage} variant="default" />
                <span className="text-[10px] text-white/20">{m.date}</span>
              </div>
              <div className="flex items-center gap-4">
                <div className="flex items-center gap-2 flex-1 justify-end">
                  <span className="text-sm text-white/70">{m.home_team}</span>
                  <span className="text-lg">{m.home_flag}</span>
                </div>
                <div className="flex-shrink-0 flex items-center gap-1.5">
                  <span className="font-bold text-gold-400 text-sm">{p.home_win_pct}%</span>
                  <span className="text-white/10 text-xs">{p.draw_pct}%</span>
                  <span className="text-white/40 text-sm">{p.away_win_pct}%</span>
                </div>
                <div className="flex items-center gap-2 flex-1">
                  <span className="text-lg">{m.away_flag}</span>
                  <span className="text-sm text-white/70">{m.away_team}</span>
                </div>
              </div>
              <div className="flex h-1.5 rounded-full overflow-hidden mt-2">
                <div className="bg-gold-400/70" style={{ width: `${p.home_win_pct}%` }} />
                <div className="bg-white/5" style={{ width: `${p.draw_pct}%` }} />
                <div className="bg-white/20" style={{ width: `${p.away_win_pct}%` }} />
              </div>
              <div className="text-[10px] text-white/20 mt-2">{p.key_battle} · 预测比分 {p.predicted_score}</div>
            </GlassCard>
          );
        })}
      </div>
    </motion.div>
  );
}
