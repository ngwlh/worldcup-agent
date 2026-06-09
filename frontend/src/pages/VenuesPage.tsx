import { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import GlassCard from '../components/ui/GlassCard';
import Badge from '../components/ui/Badge';
import Skeleton from '../components/ui/Skeleton';
import { fetchVenues } from '../lib/api';
import type { Venue } from '../lib/types';

const COUNTRY_FLAGS: Record<string, string> = { '美国': '🇺🇸', '加拿大': '🇨🇦', '墨西哥': '🇲🇽' };
const COUNTRY_COLORS: Record<string, string> = { '美国': 'bg-blue-500/5 border-blue-400/10', '加拿大': 'bg-red-500/5 border-red-400/10', '墨西哥': 'bg-green-500/5 border-green-400/10' };

export default function VenuesPage() {
  const [venues, setVenues] = useState<Venue[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchVenues().then((d) => { setVenues(d.venues || []); setLoading(false); });
  }, []);

  if (loading) return (
    <div className="max-w-5xl mx-auto px-4 md:px-6 pt-20 pb-16">
      <div className="text-center mb-8">
        <Skeleton variant="text" className="w-48 h-8 mx-auto" />
        <Skeleton variant="text" className="w-64 h-4 mx-auto mt-2" />
      </div>
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        {[...Array(6)].map((_, i) => <Skeleton key={i} variant="card" className="h-44" />)}
      </div>
    </div>
  );

  return (
    <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} className="max-w-5xl mx-auto px-4 md:px-6 pt-20 pb-16">
      <div className="text-center mb-8">
        <h1 className="font-tight text-3xl font-bold mb-2">
          <span className="gold-text">16</span><span className="text-white/60"> 座主办城市</span>
        </h1>
        <p className="text-white/30 text-sm">美国 11城 · 加拿大 2城 · 墨西哥 3城</p>
      </div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        {venues.map((v) => (
          <GlassCard key={v.id} className="p-5">
            <div className="flex items-start justify-between mb-3">
              <div>
                <div className="flex items-center gap-1.5 mb-1">
                  <span className="text-sm">{COUNTRY_FLAGS[v.country] || '🏟️'}</span>
                  <span className="text-xs text-white/20">{v.country}</span>
                </div>
                <h3 className="font-tight text-base font-semibold text-white/70">{v.name}</h3>
                <p className="text-xs text-white/30">{v.city} · {v.capacity?.toLocaleString()}座</p>
              </div>
            </div>
            {v.weather && (
              <div className="p-3 rounded-xl bg-white/[0.02] border border-white/[0.03]">
                <div className="flex items-center gap-3 text-xs text-white/50 mb-1">
                  <span>🌡 {v.weather.temp_avg}°C</span>
                  <span>💧 {v.weather.humidity}湿度</span>
                  <span>🌧 {v.weather.rain_risk}雨</span>
                </div>
                <p className="text-[11px] text-white/30 leading-relaxed">{v.weather.impact}</p>
              </div>
            )}
          </GlassCard>
        ))}
      </div>
    </motion.div>
  );
}
