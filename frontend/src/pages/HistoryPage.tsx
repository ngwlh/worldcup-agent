import { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import GlassCard from '../components/ui/GlassCard';
import Skeleton from '../components/ui/Skeleton';
import Badge from '../components/ui/Badge';

const BASE = '/api';

// Quick facts for each tournament (fallback when Wikipedia is slow)
const QUICK_FACTS: Record<number, { host: string; champion: string; runner_up: string; golden_boot: string; teams: number; matches: number }> = {
  2022: { host: '卡塔尔', champion: '阿根廷', runner_up: '法国', golden_boot: '姆巴佩 (8球)', teams: 32, matches: 64 },
  2018: { host: '俄罗斯', champion: '法国', runner_up: '克罗地亚', golden_boot: '哈里·凯恩 (6球)', teams: 32, matches: 64 },
  2014: { host: '巴西', champion: '德国', runner_up: '阿根廷', golden_boot: '哈梅斯·罗德里格斯 (6球)', teams: 32, matches: 64 },
  2010: { host: '南非', champion: '西班牙', runner_up: '荷兰', golden_boot: '托马斯·穆勒 (5球)', teams: 32, matches: 64 },
  2006: { host: '德国', champion: '意大利', runner_up: '法国', golden_boot: '米罗斯拉夫·克洛泽 (5球)', teams: 32, matches: 64 },
  2002: { host: '韩国/日本', champion: '巴西', runner_up: '德国', golden_boot: '罗纳尔多 (8球)', teams: 32, matches: 64 },
  1998: { host: '法国', champion: '法国', runner_up: '巴西', golden_boot: '达沃·苏克 (6球)', teams: 32, matches: 64 },
};

const YEARS = [2022, 2018, 2014, 2010, 2006, 2002, 1998];

export default function HistoryPage() {
  const [year, setYear] = useState(2022);
  const [wiki, setWiki] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState<any[]>([]);
  const [searching, setSearching] = useState(false);

  useEffect(() => {
    setLoading(true);
    setWiki(null);
    fetch(`${BASE}/scrape/history/${year}`)
      .then(r => r.json())
      .then(setWiki)
      .catch(() => {})
      .finally(() => setLoading(false));
  }, [year]);

  const handleSearch = async () => {
    if (!searchQuery.trim()) return;
    setSearching(true);
    try {
      const r = await fetch(`${BASE}/scrape/search?query=${encodeURIComponent(searchQuery.trim())}&limit=6`);
      const d = await r.json();
      setSearchResults(d.results || []);
    } catch { setSearchResults([]); }
    finally { setSearching(false); }
  };

  const facts = QUICK_FACTS[year];

  return (
    <div className="max-w-6xl mx-auto px-3 md:px-6 pt-20 pb-16">
      <motion.div initial={{ opacity: 0, y: 24 }} animate={{ opacity: 1, y: 0 }} className="mb-8">
        <h1 className="font-tight text-3xl md:text-4xl font-extrabold mb-1">
          <span className="gold-text">历届世界杯</span>
          <span className="text-white/90"> 历史数据</span>
        </h1>
        <p className="text-white/25 text-sm">Wikipedia 实时数据 · 赛事总结 · 冠军之路</p>
      </motion.div>

      {/* Year selector */}
      <div className="flex gap-2 mb-6 overflow-x-auto pb-2">
        {YEARS.map(y => (
          <button key={y} onClick={() => setYear(y)}
            className={`flex-shrink-0 px-4 py-2 rounded-xl text-sm font-medium transition-all ${
              y === year
                ? 'bg-gold-400/15 text-gold-400 border border-gold-400/30 shadow-glow'
                : 'text-white/30 hover:text-white/50 border border-white/5 hover:border-white/10'
            }`}>
            {y}
          </button>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        {/* LEFT: Tournament summary */}
        <div className="lg:col-span-2 space-y-4">
          {/* Quick facts */}
          {facts && (
            <GlassCard className="p-4">
              <h2 className="text-sm font-semibold text-white/40 mb-3">🏆 {year} 年世界杯快览</h2>
              <div className="grid grid-cols-3 md:grid-cols-6 gap-2">
                {[
                  { label: '主办国', value: facts.host },
                  { label: '冠军', value: facts.champion },
                  { label: '亚军', value: facts.runner_up },
                  { label: '金靴', value: facts.golden_boot },
                  { label: '参赛队', value: `${facts.teams} 队` },
                  { label: '总场次', value: `${facts.matches} 场` },
                ].map(f => (
                  <div key={f.label} className="p-2 rounded-xl bg-white/[0.02] text-center">
                    <div className="text-xs text-white/20 mb-0.5">{f.label}</div>
                    <div className="text-xs text-white/70 font-medium">{f.value}</div>
                  </div>
                ))}
              </div>
            </GlassCard>
          )}

          {/* Wikipedia extract */}
          <GlassCard className="p-4">
            <h2 className="text-sm font-semibold text-white/40 mb-3">📖 Wikipedia 赛事总结</h2>
            {loading ? (
              <div className="space-y-2">
                <Skeleton className="h-3 w-full" />
                <Skeleton className="h-3 w-5/6" />
                <Skeleton className="h-3 w-4/6" />
                <Skeleton className="h-3 w-full" />
                <Skeleton className="h-3 w-3/6" />
              </div>
            ) : wiki?.extract ? (
              <div>
                <p className="text-xs text-white/55 leading-relaxed whitespace-pre-line">{wiki.extract.slice(0, 2500)}</p>
                {wiki.url && (
                  <a href={wiki.url} target="_blank" rel="noopener noreferrer"
                    className="inline-block mt-3 text-[10px] text-gold-400/60 hover:text-gold-400 transition-colors">
                    在 Wikipedia 阅读全文 →
                  </a>
                )}
              </div>
            ) : (
              <p className="text-xs text-white/20 py-4 text-center">Wikipedia 数据加载中，请稍后重试...</p>
            )}
          </GlassCard>
        </div>

        {/* RIGHT: Search panel */}
        <div className="space-y-4">
          <GlassCard className="p-4">
            <h2 className="text-sm font-semibold text-white/40 mb-3">🔍 搜索世界杯</h2>
            <div className="flex gap-2">
              <input value={searchQuery} onChange={e => setSearchQuery(e.target.value)}
                onKeyDown={e => e.key === 'Enter' && handleSearch()}
                placeholder="球队、球员、赛事..."
                className="flex-1 bg-white/[0.03] border border-white/5 rounded-xl px-3 py-2 text-xs text-white/70 placeholder-white/15 outline-none focus:border-gold-400/30" />
              <button onClick={handleSearch} disabled={searching}
                className="px-4 py-2 bg-gold-400/10 text-gold-400 border border-gold-400/20 rounded-xl text-xs font-medium hover:bg-gold-400/15 transition-colors">
                {searching ? '搜索中...' : '搜索'}
              </button>
            </div>
            {searchResults.length > 0 && (
              <div className="mt-3 space-y-1.5">
                {searchResults.map((r: any) => (
                  <a key={r.pageid || r.title}
                    href={`https://en.wikipedia.org/wiki/${encodeURIComponent(r.title)}`}
                    target="_blank" rel="noopener noreferrer"
                    className="block p-2 rounded-lg hover:bg-white/[0.03] transition-colors border border-transparent hover:border-white/[0.03]">
                    <div className="text-[11px] text-white/60">{r.title}</div>
                    {r.snippet && (
                      <div className="text-[9px] text-white/20 mt-0.5 line-clamp-2"
                        dangerouslySetInnerHTML={{ __html: r.snippet.replace(/<[^>]+>/g, '') }} />
                    )}
                  </a>
                ))}
              </div>
            )}
          </GlassCard>

          {/* Tournament facts timeline */}
          <GlassCard className="p-4">
            <h2 className="text-sm font-semibold text-white/40 mb-3">📅 世界杯历史</h2>
            <div className="space-y-1">
              {YEARS.map(y => {
                const f = QUICK_FACTS[y];
                return (
                  <button key={y} onClick={() => setYear(y)}
                    className={`w-full text-left p-2 rounded-lg transition-all flex items-center gap-2 ${
                      y === year ? 'bg-gold-400/5 border border-gold-400/10' : 'hover:bg-white/[0.02] border border-transparent'
                    }`}>
                    <span className="text-[11px] text-white/20 w-8 flex-shrink-0">{y}</span>
                    <span className="text-[11px] text-white/50 flex-1">{f?.champion || '—'}</span>
                    <span className="text-[9px] text-white/15">{f?.host || ''}</span>
                  </button>
                );
              })}
            </div>
          </GlassCard>
        </div>
      </div>
    </div>
  );
}
