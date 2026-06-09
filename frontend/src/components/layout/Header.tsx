import { Link, useLocation } from 'react-router-dom';
import { useEffect, useState } from 'react';

const NAV = [
  { to: '/', label: '概览' },
  { to: '/matches', label: '赛程' },
  { to: '/predictions', label: 'AI预测' },
  { to: '/standings', label: '球队' },
  { to: '/venues', label: '场馆' },
  { to: '/history', label: '历史' },
  { to: '/chat', label: 'AI问答' },
];

function Countdown() {
  const [days, setDays] = useState(0);

  useEffect(() => {
    const target = new Date('2026-06-11T00:00:00Z').getTime();
    const update = () => {
      const now = Date.now();
      const diff = target - now;
      setDays(Math.max(0, Math.ceil(diff / (1000 * 60 * 60 * 24))));
    };
    update();
    const id = setInterval(update, 86400000);
    return () => clearInterval(id);
  }, []);

  if (days <= 0) return null;

  return (
    <div className="hidden lg:flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-gold-400/5 border border-gold-400/10">
      <span className="w-1.5 h-1.5 rounded-full bg-gold-400 animate-pulse" />
      <span className="text-[10px] text-gold-400/80 font-medium">距开幕</span>
      <span className="text-[11px] text-gold-400 font-bold tabular-nums">{days}</span>
      <span className="text-[10px] text-gold-400/60">天</span>
    </div>
  );
}

export default function Header() {
  const { pathname } = useLocation();
  const [scrolled, setScrolled] = useState(false);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 10);
    window.addEventListener('scroll', onScroll);
    return () => window.removeEventListener('scroll', onScroll);
  }, []);

  return (
    <header className="fixed top-0 left-0 right-0 z-50">
      {/* Backdrop */}
      <div className={`
        absolute inset-0 transition-all duration-300
        ${scrolled 
          ? 'bg-[#0A0A0F]/90 backdrop-blur-2xl border-b border-white/[0.04] shadow-lg shadow-black/20' 
          : 'bg-gradient-to-b from-[#0A0A0F]/80 to-transparent'}
      `} />

      <div className="relative max-w-6xl mx-auto px-3 md:px-6 h-14 flex items-center justify-between">
        {/* Logo */}
        <Link to="/" className="flex items-center gap-2.5 group flex-shrink-0">
          <div className="w-8 h-8 rounded-xl bg-gradient-to-br from-gold-300 to-gold-600 flex items-center justify-center shadow-glow group-hover:shadow-glow-lg transition-all duration-300 group-hover:scale-105">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#0A0A0F" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
              <circle cx="12" cy="12" r="10"/>
              <circle cx="12" cy="12" r="4"/>
              <line x1="12" y1="2" x2="12" y2="6"/>
              <line x1="12" y1="18" x2="12" y2="22"/>
              <line x1="2" y1="12" x2="6" y2="12"/>
              <line x1="18" y1="12" x2="22" y2="12"/>
            </svg>
          </div>
          <div className="flex items-center gap-2">
            <span className="font-tight text-base font-bold tracking-tight">
              <span className="bg-gradient-to-r from-gold-300 to-gold-500 bg-clip-text text-transparent">2026</span>
            </span>
            <span className="text-white/20 text-xs font-medium hidden sm:inline">世界杯</span>
          </div>
        </Link>

        {/* Center: Countdown + Nav */}
        <div className="flex items-center gap-4">
          <Countdown />

          <nav className="flex items-center">
            {NAV.map(({ to, label }) => {
              const active = pathname === to;
              return (
                <Link 
                  key={to} 
                  to={to}
                  className={`
                    relative px-2.5 md:px-3 py-1.5 text-[11px] md:text-xs font-medium transition-all duration-200 rounded-lg
                    ${active 
                      ? 'text-gold-400' 
                      : 'text-white/30 hover:text-white/70 hover:bg-white/[0.03]'}
                  `}
                >
                  {active && (
                    <span className="absolute inset-0 rounded-lg bg-gold-400/[0.06] border border-gold-400/10" />
                  )}
                  <span className="relative z-10">{label}</span>
                  {active && (
                    <span className="absolute -bottom-[1px] left-1/2 -translate-x-1/2 w-3 h-[2px] rounded-full bg-gradient-to-r from-transparent via-gold-400 to-transparent" />
                  )}
                </Link>
              );
            })}
          </nav>
        </div>
      </div>
    </header>
  );
}