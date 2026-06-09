import { useEffect, useRef } from 'react';
import * as echarts from 'echarts';

interface RadarChartProps {
  data: {
    type: string;
    indicators?: { name: string; max: number }[];
    series?: { name: string; value: number[] }[];
  };
  className?: string;
}

const COLORS = ['#D4AF37', '#3B82F6', '#10B981', '#F43F5E', '#8B5CF6', '#F59E0B'];

export default function RadarChart({ data, className = '' }: RadarChartProps) {
  const containerRef = useRef<HTMLDivElement>(null);
  const chartRef = useRef<echarts.ECharts | null>(null);

  useEffect(() => {
    if (!containerRef.current) return;

    if (!chartRef.current) {
      chartRef.current = echarts.init(containerRef.current, 'dark');
    }

    const option: echarts.EChartsOption = {
      backgroundColor: 'transparent',
      tooltip: {
        trigger: 'item',
      },
      legend: {
        bottom: 0,
        textStyle: { color: 'rgba(255,255,255,0.5)', fontSize: 11 },
        data: data.series?.map((s) => s.name) || [],
      },
      radar: {
        center: ['50%', '48%'],
        radius: '70%',
        indicator: data.indicators || [],
        axisName: { color: 'rgba(255,255,255,0.4)', fontSize: 10 },
        splitArea: {
          areaStyle: { color: ['rgba(255,255,255,0.01)', 'rgba(255,255,255,0.03)'] },
        },
        splitLine: { lineStyle: { color: 'rgba(255,255,255,0.05)' } },
        axisLine: { lineStyle: { color: 'rgba(255,255,255,0.08)' } },
      },
      series: (data.series || []).map((s, i) => ({
        type: 'radar',
        name: s.name,
        data: [{ value: s.value, name: s.name }],
        symbol: 'circle',
        symbolSize: 4,
        lineStyle: {
          color: COLORS[i % COLORS.length],
          width: 2,
        },
        areaStyle: {
          color: new echarts.graphic.RadialGradient(0.5, 0.5, 1, [
            { offset: 0, color: COLORS[i % COLORS.length] + '40' },
            { offset: 1, color: COLORS[i % COLORS.length] + '05' },
          ]),
        },
        itemStyle: { color: COLORS[i % COLORS.length] },
      })),
    };

    chartRef.current.setOption(option, true);

    const handleResize = () => chartRef.current?.resize();
    window.addEventListener('resize', handleResize);
    return () => {
      window.removeEventListener('resize', handleResize);
    };
  }, [data]);

  useEffect(() => {
    return () => {
      chartRef.current?.dispose();
    };
  }, []);

  return <div ref={containerRef} className={`w-full h-64 ${className}`} />;
}
