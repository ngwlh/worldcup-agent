import { useEffect, useRef } from 'react';
import * as echarts from 'echarts';

interface TrendChartProps {
  data: { categories: string[]; values: number[]; name: string };
  className?: string;
}

export default function TrendChart({ data, className = '' }: TrendChartProps) {
  const containerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!containerRef.current) return;
    const chart = echarts.init(containerRef.current, 'dark');

    chart.setOption({
      backgroundColor: 'transparent',
      xAxis: {
        type: 'category',
        data: data.categories,
        axisLine: { lineStyle: { color: 'rgba(255,255,255,0.1)' } },
        axisLabel: { color: 'rgba(255,255,255,0.3)', fontSize: 10 },
      },
      yAxis: {
        type: 'value',
        splitLine: { lineStyle: { color: 'rgba(255,255,255,0.05)' } },
        axisLabel: { color: 'rgba(255,255,255,0.3)', fontSize: 10 },
      },
      series: [{
        data: data.values,
        type: 'line',
        smooth: true,
        symbol: 'circle',
        symbolSize: 6,
        lineStyle: { color: '#D4AF37', width: 2 },
        itemStyle: { color: '#D4AF37' },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(201,168,76,0.3)' },
            { offset: 1, color: 'rgba(201,168,76,0.02)' },
          ]),
        },
      }],
      grid: { left: 40, right: 20, top: 20, bottom: 30 },
    });

    return () => chart.dispose();
  }, [data]);

  return <div ref={containerRef} className={`w-full h-64 ${className}`} />;
}
