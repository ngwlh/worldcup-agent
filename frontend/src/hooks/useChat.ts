import { useState, useCallback, useRef } from 'react';
import { createChatStream } from '../lib/api';
import type { Message, ChartData, ProgressData } from '../lib/types';

let _id = 0;
function nextId() {
  return `msg_${++_id}`;
}

export function useChat() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [progress, setProgress] = useState<ProgressData | null>(null);
  const [error, setError] = useState<string | null>(null);
  const abortRef = useRef<AbortController | null>(null);

  const sendMessage = useCallback((query: string) => {
    if (!query.trim() || isLoading) return;

    setError(null);
    setIsLoading(true);

    const userMsg: Message = {
      id: nextId(),
      role: 'user',
      content: query,
      timestamp: Date.now(),
    };

    const assistantMsg: Message = {
      id: nextId(),
      role: 'assistant',
      content: '',
      isStreaming: true,
      timestamp: Date.now(),
    };

    setMessages((prev) => [...prev, userMsg, assistantMsg]);

    let analysisText = '';
    let chartData: ChartData | undefined;

    abortRef.current = createChatStream(
      query,
      (event, data) => {
        switch (event) {
          case 'intent':
            break;
          case 'progress':
            setProgress(data);
            break;
          case 'partial_data':
            setProgress((prev) => ({
              ...prev,
              step: 'crawling',
              source: data.source,
              target: data.player,
            }));
            break;
          case 'analysis_chunk':
            analysisText += typeof data === 'string' ? data : (data.content || '');
            setMessages((prev) =>
              prev.map((m) =>
                m.id === assistantMsg.id
                  ? { ...m, content: analysisText }
                  : m
              )
            );
            break;
          case 'chart':
            chartData = data;
            setMessages((prev) =>
              prev.map((m) =>
                m.id === assistantMsg.id
                  ? { ...m, chartData: data }
                  : m
              )
            );
            break;
          case 'done':
            setMessages((prev) =>
              prev.map((m) =>
                m.id === assistantMsg.id
                  ? { ...m, isStreaming: false }
                  : m
              )
            );
            setIsLoading(false);
            setProgress(null);
            break;
          case 'error':
            setError(typeof data === 'string' ? data : data.message);
            setMessages((prev) =>
              prev.map((m) =>
                m.id === assistantMsg.id
                  ? { ...m, content: '抱歉，处理您的请求时出错。请稍后重试。', isStreaming: false }
                  : m
              )
            );
            setIsLoading(false);
            setProgress(null);
            break;
        }
      },
      (errMsg) => {
        setError(errMsg);
        setIsLoading(false);
        setProgress(null);
        setMessages((prev) =>
          prev.map((m) =>
            m.id === assistantMsg.id
              ? { ...m, content: `错误: ${errMsg}`, isStreaming: false }
              : m
          )
        );
      },
      () => {
        setIsLoading(false);
        setProgress(null);
      }
    );
  }, [isLoading]);

  const cancelRequest = useCallback(() => {
    abortRef.current?.abort();
    setIsLoading(false);
    setProgress(null);
  }, []);

  return {
    messages,
    isLoading,
    progress,
    error,
    sendMessage,
    cancelRequest,
  };
}
