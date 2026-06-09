import { useEffect, useRef } from 'react';
import { useSearchParams } from 'react-router-dom';
import { motion } from 'framer-motion';
import ChatInterface from '../components/chat/ChatInterface';
import { useChat } from '../hooks/useChat';

export default function ChatPage() {
  const [searchParams] = useSearchParams();
  const { sendMessage } = useChat();
  const sentRef = useRef(false);

  useEffect(() => {
    const q = searchParams.get('q');
    if (q && !sentRef.current) {
      sentRef.current = true;
      // Small delay to let the UI mount first
      setTimeout(() => sendMessage(q), 300);
    }
    // Reset when search params change
    return () => { sentRef.current = false; };
  }, [searchParams, sendMessage]);

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="max-w-3xl mx-auto px-6 pt-20 h-[calc(100vh-6rem)] flex flex-col"
    >
      <ChatInterface />
    </motion.div>
  );
}
