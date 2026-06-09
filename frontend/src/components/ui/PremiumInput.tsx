import { forwardRef } from 'react';

interface PremiumInputProps {
  value: string;
  onChange: (value: string) => void;
  onSend: () => void;
  placeholder?: string;
  isLoading?: boolean;
  disabled?: boolean;
}

const PremiumInput = forwardRef<HTMLInputElement, PremiumInputProps>(
  ({ value, onChange, onSend, placeholder = 'Ask about any World Cup player or team...', isLoading, disabled }, ref) => {
    const handleKeyDown = (e: React.KeyboardEvent) => {
      if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        onSend();
      }
    };

    return (
      <div className="relative w-full">
        <div className={`
          flex items-center gap-3 glass rounded-2xl px-5 py-3.5 transition-all duration-300
          ${!disabled ? 'input-glow' : 'opacity-50'}
        `}>
          <div className="text-white/20 flex-shrink-0">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <circle cx="11" cy="11" r="8"/>
              <path d="m21 21-4.3-4.3"/>
            </svg>
          </div>

          <input
            ref={ref}
            type="text"
            value={value}
            onChange={(e) => onChange(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder={placeholder}
            disabled={disabled}
            className="flex-1 bg-transparent text-white placeholder-white/20 outline-none text-[15px]"
          />

          {value.trim() && (
            <button
              onClick={onSend}
              disabled={isLoading || disabled}
              className="flex-shrink-0 w-9 h-9 rounded-xl bg-gradient-to-br from-gold-400 to-gold-600 flex items-center justify-center text-white hover:shadow-glow transition-all active:scale-95 disabled:opacity-30 disabled:cursor-not-allowed"
            >
              {isLoading ? (
                <div className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin" />
              ) : (
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
                  <path d="M22 2 11 13"/>
                  <path d="m22 2-7 20-4-9-9-4 20-7z"/>
                </svg>
              )}
            </button>
          )}
        </div>
      </div>
    );
  }
);

PremiumInput.displayName = 'PremiumInput';
export default PremiumInput;
