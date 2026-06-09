import { useState, useRef, useEffect } from 'react';
import { motion } from 'framer-motion';
import PremiumInput from '../ui/PremiumInput';
import MessageBubble from './MessageBubble';
import LiveProgressBar from './LiveProgressBar';
import Skeleton from '../ui/Skeleton';
import { useChat } from '../../hooks/useChat';

export default function ChatInterface() {
  const { messages, isLoading, progress, error, sendMessage, cancelRequest } = useChat();
  const [inputValue, setInputValue] = useState('');
  const containerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (containerRef.current) {
      containerRef.current.scrollTop = containerRef.current.scrollHeight;
    }
  }, [messages]);

  const handleSend = () => {
    if (!inputValue.trim() || isLoading) return;
    sendMessage(inputValue.trim());
    setInputValue('');
  };

  const suggestions = [
    '梅西 2022世界杯进了几个球？',
    '对比梅西和姆巴佩',
    '阿根廷 2022世界杯阵容',
    '2022世界杯射手榜前十',
  ];

  return (
    <div className="flex flex-col h-full">
      <div ref={containerRef} className="flex-1 overflow-y-auto px-1 py-4 space-y-1 scroll-smooth">
        {messages.length === 0 && (
          <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} className="text-center py-16">
            <div className="w-16 h-16 mx-auto mb-5 rounded-2xl bg-gradient-to-br from-gold-400 to-gold-600 flex items-center justify-center text-2xl shadow-glow">
              ⚽
            </div>
            <h2 className="font-tight text-xl font-semibold mb-2">
              <span className="gold-text">世界杯</span>
              <span className="text-white/60"> AI 问答</span>
            </h2>
            <p className="text-white/30 text-sm mb-6">可以问我任何关于世界杯球员、球队、数据的问题</p>
            <div className="flex flex-wrap justify-center gap-2">
              {suggestions.map((s) => (
                <button
                  key={s}
                  onClick={() => setInputValue(s)}
                  className="glass-hover px-4 py-2 rounded-xl text-xs text-white/40 hover:text-white/70 transition-all"
                >
                  {s}
                </button>
              ))}
            </div>
          </motion.div>
        )}

        {messages.map((msg) => (
          <MessageBubble key={msg.id} message={msg} />
        ))}

        {isLoading && messages.length === 0 && (
          <div className="space-y-4 py-8">
            <Skeleton variant="card" />
            <Skeleton variant="chart" />
          </div>
        )}

        {error && (
          <div className="glass border-red-500/20 px-4 py-3 rounded-2xl text-sm text-red-400/80">{error}</div>
        )}

        <LiveProgressBar progress={progress} visible={isLoading} />
      </div>

      <div className="pt-3 pb-2">
        <PremiumInput
          value={inputValue}
          onChange={setInputValue}
          onSend={handleSend}
          isLoading={isLoading}
          placeholder="提问世界杯相关问题..."
        />
      </div>
    </div>
  );
}
