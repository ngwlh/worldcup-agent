import { Link } from 'react-router-dom';

const DATA_SOURCES = ['FIFA', 'Transfermarkt', 'FBref', 'Wikipedia'];

export default function Footer() {
  return (
    <footer className="relative py-10 text-center">
      <div className="max-w-6xl mx-auto px-6">
        {/* Top divider */}
        <div className="h-px bg-gradient-to-r from-transparent via-white/[0.06] to-transparent mb-8" />

        <div className="flex flex-col md:flex-row items-center justify-between gap-4">
          {/* Brand */}
          <div className="flex items-center gap-2">
            <div className="w-6 h-6 rounded-lg bg-gradient-to-br from-gold-400 to-gold-600 flex items-center justify-center">
              <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#0A0A0F" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
                <circle cx="12" cy="12" r="10"/>
                <circle cx="12" cy="12" r="4"/>
                <line x1="12" y1="2" x2="12" y2="6"/>
                <line x1="12" y1="18" x2="12" y2="22"/>
              </svg>
            </div>
            <span className="text-white/20 text-xs font-medium">2026 世界杯数据平台</span>
          </div>

          {/* Data Sources */}
          <div className="flex items-center gap-1.5 flex-wrap justify-center">
            <span className="text-white/10 text-[10px]">数据来源:</span>
            {DATA_SOURCES.map((src, i) => (
              <span key={src} className="flex items-center gap-1.5">
                <span className="text-white/15 text-[10px]">{src}</span>
                {i < DATA_SOURCES.length - 1 && (
                  <span className="w-px h-2 bg-white/[0.06]" />
                )}
              </span>
            ))}
          </div>

          {/* Links */}
          <div className="flex items-center gap-4">
            <Link to="/chat" className="text-white/15 hover:text-gold-400/60 text-[10px] transition-colors">
              AI 问答
            </Link>
            <Link to="/predictions" className="text-white/15 hover:text-gold-400/60 text-[10px] transition-colors">
              AI 预测
            </Link>
          </div>
        </div>

        <p className="text-white/[0.04] text-[10px] mt-6">
          © 2026 FIFA World Cup Data Agent. Not affiliated with FIFA.
        </p>
      </div>
    </footer>
  );
}