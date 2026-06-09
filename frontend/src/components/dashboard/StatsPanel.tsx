import { useEffect, useState } from 'react';
import GlassCard from '../ui/GlassCard';
import { fetchCacheStatus } from '../../lib/api';

export default function StatsPanel() {
  const [status, setStatus] = useState<any>(null);

  useEffect(() => {
    fetchCacheStatus().then(setStatus).catch(() => {});
  }, []);

  if (!status) return null;

  return (
    <GlassCard className="p-5">
      <h3 className="font-tight text-sm font-semibold text-white/50 mb-4">Cache Status</h3>
      <div className="grid grid-cols-2 gap-4">
        <div className="text-center">
          <div className="text-2xl font-bold gold-text">{status.l1?.fresh ?? 0}</div>
          <div className="text-[10px] text-white/30 mt-1">Fresh Cache Entries</div>
        </div>
        <div className="text-center">
          <div className="text-2xl font-bold text-white/60">{status.snapshot_count ?? 0}</div>
          <div className="text-[10px] text-white/30 mt-1">Snapshot Files</div>
        </div>
      </div>
    </GlassCard>
  );
}
