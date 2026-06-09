import { useState, useEffect, useRef } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import * as echarts from 'echarts';
import GlassCard from '../components/ui/GlassCard';
import Badge from '../components/ui/Badge';
import Skeleton from '../components/ui/Skeleton';
import AnimatedCounter from '../components/ui/AnimatedCounter';
import { fetchPlayerFullDetail } from '../lib/api';
import { label, TAB_LABELS, POSITION_LABELS } from '../lib/labels';
import type { PlayerDetail } from '../lib/types';

const INFO_GRID_KEYS = ['nationality', 'birth', 'age', 'height', 'foot', 'number', 'club', 'value'];

function InfoGrid({ player }: { player: PlayerDetail }) {
  const meta = player.meta || {};
  const items: { key: string; value: string }[] = [
    { key: 'nationality', value: meta.nationality || '' },
    { key: 'birth', value: meta.birth || '' },
    { key: 'age', value: meta.age ? `${meta.age}岁` : '' },
    { key: 'height', value: meta.height || '' },
    { key: 'foot', value: meta.foot || '' },
    { key: 'number', value: meta.number ? `#${meta.number}` : '' },
    { key: 'club', value: meta.club || '' },
    { key: 'value', value: (player as any).value || '' },
  ];

  return (
    <GlassCard className="p-4">
      <h3 className="text-sm font-semibold text-white/60 mb-3">基本信息</h3>
      <div className="grid grid-cols-2 md:grid-cols-4 gap-2">
        {items.filter(i => i.value).map((item) => (
          <div key={item.key} className="px-3 py-2 rounded-lg bg-white/[0.03]">
            <div className="text-[9px] text-white/25 uppercase mb-0.5">{label(item.key)}</div>
            <div className="text-xs text-white/80 font-medium">{item.value}</div>
          </div>
        ))}
      </div>
    </GlassCard>
  );
}

function StrengthBadges({ strengths }: { strengths: string[] }) {
  if (!strengths || strengths.length === 0) return null;
  return (
    <div className="flex flex-wrap gap-1.5 mt-2">
      {strengths.map((s) => (
        <span key={s} className="px-2 py-0.5 text-[10px] rounded-full bg-gold-400/8 border border-gold-400/15 text-gold-400/70">
          {s}
        </span>
      ))}
    </div>
  );
}

function getMainPosition(position: string): string {
  const p = position.toUpperCase();
  if (['GK'].some(x => p.includes(x))) return 'GK';
  if (['CB', 'RB', 'LB', 'RWB', 'LWB', 'DF', '后卫'].some(x => p.includes(x))) return 'DF';
  if (['ST', 'CF', 'LW', 'RW', 'FW', 'FORWARD', '前锋', '中锋', '边锋', '锋'].some(x => p.includes(x))) return 'FW';
  return 'MF';
}

const POSITION_RADAR: Record<string, { name: string; max: number }[]> = {
  FW: [
    { name: '进球', max: 10 }, { name: '助攻', max: 10 },
    { name: '射门/90', max: 5 }, { name: '射正率', max: 100 },
    { name: '盘带成功率', max: 100 }, { name: '关键传球', max: 10 },
  ],
  MF: [
    { name: '传球准确率', max: 100 }, { name: '关键传球', max: 10 },
    { name: '渐进传球', max: 20 }, { name: '抢断/90', max: 5 },
    { name: '拦截/90', max: 5 }, { name: '盘带成功率', max: 100 },
  ],
  DF: [
    { name: '抢断/90', max: 5 }, { name: '拦截/90', max: 5 },
    { name: '解围/90', max: 10 }, { name: '空中对抗率', max: 100 },
    { name: '传球准确率', max: 100 }, { name: '封堵/90', max: 5 },
  ],
  GK: [
    { name: '扑救率', max: 100 }, { name: '零封率', max: 100 },
    { name: '失球/90', max: 3 }, { name: '传球准确率', max: 100 },
    { name: '点球扑救率', max: 100 }, { name: '出击', max: 10 },
  ],
};

export default function PlayerDetailPage() {
  const { name } = useParams<{ name: string }>();
  const navigate = useNavigate();
  const [player, setPlayer] = useState<PlayerDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('standard');
  const chartRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!name) return;
    setLoading(true);
    fetchPlayerFullDetail(name)
      .then(setPlayer)
      .catch(() => navigate('/'))
      .finally(() => setLoading(false));
  }, [name, navigate]);

  useEffect(() => {
    if (!player || !chartRef.current) return;
    const chart = echarts.init(chartRef.current, 'dark', { devicePixelRatio: 2 });
    const pos = getMainPosition(player.meta?.position || 'MF');
    const indicators = POSITION_RADAR[pos] || POSITION_RADAR.MF;

    const seed = player.seed_stats || {};
    const percentiles = player.normalized?.percentiles || {};

    const values = indicators.map((ind) => {
      const score = percentiles[`${ind.name}_pct`]
        ?? seed[ind.name as keyof typeof seed]
        ?? ind.max * 0.35;
      return typeof score === 'number' ? Math.min(score, ind.max) : ind.max * 0.35;
    });

    chart.setOption({
      backgroundColor: 'transparent',
      tooltip: { trigger: 'item' },
      legend: {
        bottom: 0,
        textStyle: { color: 'rgba(255,255,255,0.4)', fontSize: 10 },
      },
      radar: {
        center: ['50%', '48%'],
        radius: '68%',
        indicator: indicators,
        axisName: { color: 'rgba(255,255,255,0.5)', fontSize: 10 },
        splitArea: { areaStyle: { color: ['rgba(212,175,55,0.03)', 'rgba(212,175,55,0.06)'] } },
        splitLine: { lineStyle: { color: 'rgba(212,175,55,0.12)' } },
        axisLine: { lineStyle: { color: 'rgba(212,175,55,0.08)' } },
      },
      series: [{
        type: 'radar',
        name: player.meta?.name || '',
        data: [{
          value: values,
          name: player.meta?.name || '',
          areaStyle: { color: 'rgba(212,175,55,0.25)' },
        }],
        symbol: 'circle', symbolSize: 5,
        lineStyle: { color: '#D4AF37', width: 2 },
        itemStyle: { color: '#D4AF37' },
      }],
    });
    chart.resize();

    const handleResize = () => chart.resize();
    window.addEventListener('resize', handleResize);
    return () => { window.removeEventListener('resize', handleResize); chart.dispose(); };
  }, [player]);

  if (loading) return (
    <div className="max-w-6xl mx-auto px-4 py-24 space-y-6">
      <Skeleton variant="avatar" className="w-24 h-24 mx-auto rounded-full" />
      <Skeleton variant="text" lines={2} />
      <Skeleton variant="card" className="h-36" />
      <Skeleton variant="chart" className="h-72" />
      <Skeleton variant="card" className="h-48" />
    </div>
  );

  if (!player) return null;

  const meta = player.meta || {};
  const fbref = player.fbref || {};
  const seed = player.seed_stats || {};
  const wc = player.worldcup || {};
  const pos = getMainPosition(meta.position || 'MF');
  const posLabel = POSITION_LABELS[pos] || meta.position;

  const statTabs = [
    { key: 'standard', data: { ...seed, ...wc, ...(fbref.standard || {}) } },
    { key: 'shooting', data: fbref.shooting || {} },
    { key: 'passing', data: fbref.passing || {} },
    { key: 'defensive', data: fbref.defensive || {} },
    { key: 'possession', data: fbref.possession || {} },
    { key: 'gca', data: fbref.gca || {} },
    ...(fbref.goalkeeper && Object.keys(fbref.goalkeeper).length > 0
      ? [{ key: 'goalkeeper' as string, data: fbref.goalkeeper }] : []),
  ];

  const activeTabData = statTabs.find(t => t.key === activeTab);

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="max-w-6xl mx-auto px-4 pt-24 pb-16 space-y-5"
    >
      {/* --- Identity Header --- */}
      <GlassCard className="p-5 md:p-6" glowOnHover>
        <div className="flex flex-col md:flex-row items-center gap-5">
          {/* Avatar */}
          <div className="w-20 h-20 md:w-24 md:h-24 rounded-full bg-gradient-to-br from-gold-400/25 via-gold-500/10 to-gold-600/20 border-2 border-gold-400/25 flex items-center justify-center text-3xl md:text-4xl shrink-0">
            {meta.flag || '⚽'}
          </div>

          <div className="flex-1 text-center md:text-left">
            <div className="flex items-center gap-2 justify-center md:justify-start flex-wrap">
              <h1 className="text-2xl md:text-3xl font-bold text-white/90">{meta.name || name}</h1>
              <span className="text-gold-400/60 text-xs bg-gold-400/8 px-2 py-0.5 rounded-full">
                {posLabel}
              </span>
            </div>

            <div className="flex flex-wrap gap-1.5 justify-center md:justify-start mt-2">
              {meta.club && <Badge label={meta.club} variant="default" />}
              {meta.number && <Badge label={`#${meta.number}`} variant="gold" />}
              {meta.height && <Badge label={meta.height} variant="default" />}
              {meta.foot && <Badge label={meta.foot} variant="default" />}
              {(player as any).value && (
                <Badge label={(player as any).value} variant="tm" />
              )}
            </div>

            {/* Bio */}
            {(meta.bio || (player as any).note) && (
              <p className="text-xs text-white/35 mt-2 max-w-xl">
                {meta.bio || (player as any).note}
              </p>
            )}

            {/* Strengths */}
            {meta.strengths && meta.strengths.length > 0 && (
              <StrengthBadges strengths={meta.strengths} />
            )}
          </div>
        </div>
      </GlassCard>

      {/* --- Info Grid --- */}
      <InfoGrid player={player} />

      {/* --- Key Stats --- */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
        {[
          { label: '出场', value: wc.appearances || seed.appearances || 0 },
          { label: '进球', value: wc.goals || seed.goals || 0 },
          { label: '助攻', value: wc.assists || seed.assists || 0 },
          { label: '评分', value: wc.rating || seed.rating || 0, isFloat: true },
        ].map(m => (
          <GlassCard key={m.label} className="p-4 text-center">
            <div className="text-[10px] text-white/30 uppercase tracking-wider">{m.label}</div>
            <div className="text-3xl font-bold text-gold-400 mt-1">
              {m.isFloat ? (
                <span className="tabular-nums">{typeof m.value === 'number' ? m.value.toFixed(2) : m.value}</span>
              ) : (
                <AnimatedCounter value={typeof m.value === 'number' ? m.value : 0} />
              )}
            </div>
          </GlassCard>
        ))}
      </div>

      {/* --- Radar Chart --- */}
      <GlassCard className="p-4">
        <h3 className="text-sm font-semibold text-white/60 mb-1">
          {pos === 'FW' ? '前锋能力雷达' : pos === 'MF' ? '中场能力雷达' : pos === 'DF' ? '后卫能力雷达' : '门将能力雷达'}
        </h3>
        <div ref={chartRef} className="w-full h-72" />
      </GlassCard>

      {/* --- Detailed Stats Tabs --- */}
      <GlassCard className="p-4">
        <h3 className="text-sm font-semibold text-white/60 mb-3">详细数据</h3>
        <div className="flex flex-wrap gap-1.5 mb-4">
          {statTabs.map(tab => (
            <button
              key={tab.key}
              onClick={() => setActiveTab(tab.key)}
              className={`px-3 py-1.5 rounded-lg text-xs transition-all ${
                activeTab === tab.key
                  ? 'bg-gold-400/20 text-gold-400 border border-gold-400/30'
                  : 'bg-white/[0.03] text-white/40 hover:bg-white/[0.06] border border-transparent'
              }`}
            >
              {TAB_LABELS[tab.key] || label(tab.key)}
            </button>
          ))}
        </div>

        {activeTabData && Object.keys(activeTabData.data).length > 0 ? (
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-2">
            {Object.entries(activeTabData.data)
              .filter(([, v]) => typeof v === 'number' || (typeof v === 'string' && v))
              .slice(0, 24)
              .map(([key, value]) => (
                <div key={key} className="flex justify-between items-center px-3 py-2 rounded-lg bg-white/[0.03]">
                  <span className="text-xs text-white/40">{label(key)}</span>
                  <span className="text-xs font-semibold text-white/80 tabular-nums">
                    {typeof value === 'number' ? (Number.isInteger(value) ? String(value) : value.toFixed(1)) : String(value)}
                  </span>
                </div>
              ))}
          </div>
        ) : (
          <p className="text-white/20 text-xs text-center py-10">
            暂无 {activeTabData ? TAB_LABELS[activeTabData.key] || label(activeTabData.key) : ''} 数据（比赛尚未开始）
          </p>
        )}
      </GlassCard>

      {/* --- Back --- */}
      <div className="text-center pb-8">
        <button
          onClick={() => navigate(-1)}
          className="px-5 py-2 rounded-xl bg-white/[0.02] border border-white/[0.04] text-white/40 hover:text-white/70 hover:border-white/[0.08] text-xs transition-all"
        >
          返回
        </button>
      </div>
    </motion.div>
  );
}
