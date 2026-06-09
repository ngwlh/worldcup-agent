interface StreamingTextProps {
  text: string;
  isStreaming: boolean;
  className?: string;
}

export default function StreamingText({ text, isStreaming, className = '' }: StreamingTextProps) {
  return (
    <div className={className}>
      <p className="text-[15px] leading-relaxed text-white/85 whitespace-pre-wrap">
        {text}
        {isStreaming && (
          <span className="inline-block w-0.5 h-4 bg-gold-400 ml-0.5 animate-pulse-gold align-text-bottom" />
        )}
      </p>
    </div>
  );
}
