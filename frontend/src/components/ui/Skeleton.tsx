interface SkeletonProps {
  className?: string;
  variant?: 'text' | 'card' | 'chart' | 'avatar';
  lines?: number;
}

export default function Skeleton({ className = '', variant = 'text', lines = 3 }: SkeletonProps) {
  if (variant === 'card') {
    return (
      <div className={`glass p-5 space-y-4 ${className}`}>
        <div className="shimmer-bg h-5 rounded-lg w-1/3" />
        <div className="shimmer-bg h-4 rounded-lg w-full" />
        <div className="shimmer-bg h-4 rounded-lg w-3/4" />
        <div className="flex gap-3 pt-2">
          <div className="shimmer-bg h-16 w-16 rounded-xl" />
          <div className="shimmer-bg h-16 w-16 rounded-xl" />
          <div className="shimmer-bg h-16 w-16 rounded-xl" />
        </div>
      </div>
    );
  }

  if (variant === 'chart') {
    return (
      <div className={`glass p-5 ${className}`}>
        <div className="shimmer-bg h-5 rounded-lg w-1/4 mb-4" />
        <div className="shimmer-bg h-48 rounded-xl w-full" />
      </div>
    );
  }

  if (variant === 'avatar') {
    return <div className={`shimmer-bg rounded-full ${className}`} />;
  }

  return (
    <div className={`space-y-2 ${className}`}>
      {Array.from({ length: lines }).map((_, i) => (
        <div
          key={i}
          className="shimmer-bg h-3.5 rounded-md"
          style={{ width: `${i === lines - 1 ? 60 : 85 + Math.random() * 10}%` }}
        />
      ))}
    </div>
  );
}
