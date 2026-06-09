import { useEffect, useRef } from 'react';
import * as echarts from 'echarts';
import GlassCard from '../ui/GlassCard';
import Skeleton from '../ui/Skeleton';
import type { TeamComparison } from '../../lib/types';

interface Props {
  data: TeamComparison | null;
  isLoading: boolean;
}

const RADAR_COLORS = ['#D4AF37', '#3B82F6', '#EF4444', '#10B981', '#8B5CF6', '#F59E0B'];

function StatBar({ label, valueA, valueB, maxVal, unit }: {
  label: string; valueA: number; valueB: number; maxVal: number; unit?: string;
}) {
  const pctA = Math.min((valueA / Math.max(maxVal, 1)) * 100, 100);
  const pctB = Math.min((valueB / Math.max(maxVal, 1)) * 100, 100);
  return (
    <div className="mb-3">
      <div className="flex justify-between text-sm text-white/60 mb-1">
        <span>{valueA}{unit || ''}</span>
        <span className="text-white/80 font-medium">{label}</span>
        <span>{valueB}{unit || ''}</span>
      </div>
      <div className="flex gap-1 items-center">
        <div className="flex-1 h-2 rounded-full bg-white/5 overflow-hidden">
          <div className="h-full rounded-full bg-gold-400/70" style={{ width: `${pctA}%`, marginLeft: 'auto' }} />
        </div>
        <div className="w-4 text-center text-xs text-white/30">VS</div>
        <div className="flex-1 h-2 rounded-full bg-white/5 overflow-hidden">
          <div className="h-full rounded-full bg-blue-400/70" style={{ width: `${pctB}%` }} />
        </div>
      </div>
    </div>
  );
}

export default function TeamCompare({ data, isLoading }: Props) {
  const radarRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!data?.radar_data || !radarRef.current) return;
    const chart = echarts.init(radarRef.current, undefined, { devicePixelRatio: 2 });

    const { indicators, series } = data.radar_data;
    chart.setOption({
      backgroundColor: 'transparent',
      legend: {
        bottom: 0, textStyle: { color: '#fff', fontSize: 10 },
        data: series?.map((s: any) => s.name) || [],
      },
      radar: {
        center: ['50%', '50%'],
        radius: '60%',
        indicator: indicators || [],
        axisName: { color: '#fff', fontSize: 10 },
        splitArea: { areaStyle: { color: ['rgba(255,255,255,0.02)', 'rgba(255,255,255,0.04)'] } },
        splitLine: { lineStyle: { color: 'rgba(255,255,255,0.1)' } },
        axisLine: { lineStyle: { color: 'rgba(255,255,255,0.08)' } },
      },
      series: (series || []).map((s: any, i: number) => ({
        type: 'radar',
        name: s.name,
        data: [{ value: s.value, name: s.name }],
        symbol: 'circle',
        symbolSize: 3,
        lineStyle: { color: RADAR_COLORS[i % RADAR_COLORS.length], width: 1.5 },
        itemStyle: { color: RADAR_COLORS[i % RADAR_COLORS.length] },
        areaStyle: { color: RADAR_COLORS[i % RADAR_COLORS.length] + '20' },
      })),
    });
    chart.resize();

    const handleResize = () => chart.resize();
    window.addEventListener('resize', handleResize);
    return () => { window.removeEventListener('resize', handleResize); chart.dispose(); };
  }, [data]);

  if (isLoading) return (
    <div className="space-y-4">
      <Skeleton variant="chart" className="h-80" />
      <Skeleton variant="card" className="h-48" />
      <Skeleton variant="card" className="h-48" />
      <Skeleton variant="card" className="h-40" />
    </div>
  );

  if (!data) return null;

  const attack = data.attack || {};
  const defense = data.defense || {};
  const goalkeeper = data.goalkeeper || {};

  const aAttack = (attack as any).team_a?.metrics || {};
  const bAttack = (attack as any).team_b?.metrics || {};
  const aDefense = (defense as any).team_a?.metrics || {};
  const bDefense = (defense as any).team_b?.metrics || {};
  const aGK = (goalkeeper as any).team_a?.metrics || {};
  const bGK = (goalkeeper as any).team_b?.metrics || {};

  return (
    <div className="space-y-6 fade-in">
      {/* Team selector header is in ComparePage */}

      {/* Radar chart */}
      <GlassCard className="p-4">
        <h3 className="text-lg font-semibold text-white/80 mb-2 text-center">综合对比</h3>
        <div ref={radarRef} className="w-full h-80" />
      </GlassCard>

      {/* Attack comparison */}
      <GlassCard className="p-4">
        <h3 className="text-lg font-semibold text-white/80 mb-4">
          <span className="inline-block w-2 h-2 rounded-full bg-gold-400 mr-2" />
          进攻位 ({data.team_a} {attack.team_a?.player_count || '?'}人 vs {data.team_b} {attack.team_b?.player_count || '?'}人)
        </h3>
        <StatBar label="射门/90" valueA={aAttack.shots_total || 0} valueB={bAttack.shots_total || 0} maxVal={10} />
        <StatBar label="传球准确率" valueA={aAttack.pass_accuracy || 0} valueB={bAttack.pass_accuracy || 0} maxVal={100} unit="%" />
        <StatBar label="盘带成功率" valueA={aAttack.dribble_success_pct || 0} valueB={bAttack.dribble_success_pct || 0} maxVal={100} unit="%" />
        <StatBar label="关键传球" valueA={aAttack.key_passes || 0} valueB={bAttack.key_passes || 0} maxVal={10} />
        {(Object.keys(aAttack).length === 0 && Object.keys(bAttack).length === 0) && (
          <p className="text-white/40 text-center py-4">暂无进攻位数据（赛事尚未开始）</p>
        )}
      </GlassCard>

      {/* Defense comparison */}
      <GlassCard className="p-4">
        <h3 className="text-lg font-semibold text-white/80 mb-4">
          <span className="inline-block w-2 h-2 rounded-full bg-red-400 mr-2" />
          防守位 ({data.team_a} {defense.team_a?.player_count || '?'}人 vs {data.team_b} {defense.team_b?.player_count || '?'}人)
        </h3>
        <StatBar label="抢断/90" valueA={aDefense.tackles || 0} valueB={bDefense.tackles || 0} maxVal={15} />
        <StatBar label="拦截/90" valueA={aDefense.interceptions || 0} valueB={bDefense.interceptions || 0} maxVal={10} />
        <StatBar label="解围/90" valueA={aDefense.clearances || 0} valueB={bDefense.clearances || 0} maxVal={20} />
        <StatBar label="空中对抗率" valueA={aDefense.aerial_win_pct || 0} valueB={bDefense.aerial_win_pct || 0} maxVal={100} unit="%" />
        {(Object.keys(aDefense).length === 0 && Object.keys(bDefense).length === 0) && (
          <p className="text-white/40 text-center py-4">暂无防守位数据（赛事尚未开始）</p>
        )}
      </GlassCard>

      {/* Goalkeeper comparison */}
      <GlassCard className="p-4">
        <h3 className="text-lg font-semibold text-white/80 mb-4">
          <span className="inline-block w-2 h-2 rounded-full bg-purple-400 mr-2" />
          守门员 ({data.team_a} {goalkeeper.team_a?.player_count || '?'}人 vs {data.team_b} {goalkeeper.team_b?.player_count || '?'}人)
        </h3>
        <StatBar label="扑救率" valueA={aGK.save_pct || 0} valueB={bGK.save_pct || 0} maxVal={100} unit="%" />
        <StatBar label="零封" valueA={aGK.clean_sheets || 0} valueB={bGK.clean_sheets || 0} maxVal={10} />
        <StatBar label="失球/90" valueA={aGK.goals_against || 0} valueB={bGK.goals_against || 0} maxVal={3} />
        {(Object.keys(aGK).length === 0 && Object.keys(bGK).length === 0) && (
          <p className="text-white/40 text-center py-4">暂无守门员数据（赛事尚未开始）</p>
        )}
      </GlassCard>
    </div>
  );
}
