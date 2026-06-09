import { motion } from 'framer-motion';
import StreamingText from '../ui/StreamingText';
import RadarChart from '../player/RadarChart';
import type { Message } from '../../lib/types';

interface MessageBubbleProps {
  message: Message;
}

export default function MessageBubble({ message }: MessageBubbleProps) {
  const isUser = message.role === 'user';

  return (
    <motion.div
      initial={{ opacity: 0, y: 12, scale: 0.98 }}
      animate={{ opacity: 1, y: 0, scale: 1 }}
      transition={{ duration: 0.35 }}
      className={`flex ${isUser ? 'justify-end' : 'justify-start'} mb-5`}
    >
      <div className={`max-w-[85%] ${isUser ? 'order-1' : ''}`}>
        {!isUser && (
          <div className="flex items-center gap-2 mb-1.5 ml-1">
            <div className="w-5 h-5 rounded-lg bg-gradient-to-br from-gold-400 to-gold-600 flex items-center justify-center text-[10px] shadow-glow">
              ⚽
            </div>
            <span className="text-[11px] text-white/25 font-medium">世界杯数据助手</span>
          </div>
        )}

        <div
          className={`px-5 py-3.5 ${
            isUser
              ? 'bg-gradient-to-br from-gold-400/15 to-gold-400/5 border border-gold-400/20 rounded-2xl rounded-tr-md shadow-glow'
              : 'glass rounded-2xl rounded-tl-md'
          }`}
        >
          {isUser ? (
            <p className="text-[15px] text-white/90">{message.content}</p>
          ) : (
            <StreamingText text={message.content} isStreaming={message.isStreaming || false} />
          )}

          {message.chartData && message.chartData.type === 'radar' && !message.isStreaming && (
            <div className="mt-4 -mx-1">
              <RadarChart data={message.chartData} />
            </div>
          )}
        </div>
      </div>
    </motion.div>
  );
}
