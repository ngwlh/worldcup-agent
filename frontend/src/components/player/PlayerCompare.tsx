import { motion } from 'framer-motion';
import GlassCard from '../ui/GlassCard';
import RadarChart from './RadarChart';
import Badge from '../ui/Badge';
import type { ChartData } from '../../lib/types';

interface PlayerCompareProps {
  chartData?: ChartData;
  playerNames: string[];
  isLoading: boolean;
}

const MOCK_INDICATORS = [
  { name: 'Goals', max: 10 },
  { name: 'Assists', max: 10 },
  { name: 'Apps', max: 10 },
  { name: 'Mins(×90)', max: 10 },
  { name: 'xG', max: 10 },
  { name: 'Rating', max: 10 },
];

const MOCK_SERIES = [
  { name: 'Loading...', value: [0, 0, 0, 0, 0, 0] },
];

export default function PlayerCompare({ chartData, playerNames, isLoading }: PlayerCompareProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="space-y-6"
    >
      <div className="flex items-center gap-3">
        <h2 className="font-tight text-xl font-semibold">
          <span className="gold-text">Compare</span>
          <span className="text-white/60"> Players</span>
        </h2>
        <div className="flex gap-2">
          {playerNames.map((name) => (
            <Badge key={name} label={name} variant="gold" />
          ))}
        </div>
        {isLoading && (
          <span className="text-xs text-white/30 animate-pulse-gold">Fetching data...</span>
        )}
      </div>

      <GlassCard glowOnHover className="p-5">
        {chartData ? (
          <RadarChart data={chartData} className="h-80" />
        ) : (
          <RadarChart data={{ type: 'radar', indicators: MOCK_INDICATORS, series: MOCK_SERIES }} className="h-80 opacity-30" />
        )}
      </GlassCard>
    </motion.div>
  );
}
