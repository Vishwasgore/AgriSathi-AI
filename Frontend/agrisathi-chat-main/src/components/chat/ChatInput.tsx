import { useState } from "react";
import { SendHorizonal } from "lucide-react";

interface ChatInputProps {
  onSend: (message: string) => void;
  disabled?: boolean;
}

export const ChatInput = ({ onSend, disabled }: ChatInputProps) => {
  const [value, setValue] = useState("");

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!value.trim() || disabled) return;
    onSend(value.trim());
    setValue("");
  };

  return (
    <form onSubmit={handleSubmit} className="relative">
      <div className="flex items-end gap-2 bg-card rounded-2xl shadow-elevated border border-border p-2">
        <textarea
          value={value}
          onChange={(e) => setValue(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              handleSubmit(e);
            }
          }}
          placeholder="Ask AgriSathi AI anything about farming..."
          rows={1}
          className="flex-1 resize-none bg-transparent border-none outline-none text-foreground placeholder:text-muted-foreground text-[15px] px-3 py-2 max-h-32 min-h-[40px] font-body"
        />
        <button
          type="submit"
          disabled={!value.trim() || disabled}
          className="flex-shrink-0 w-10 h-10 rounded-xl gradient-primary flex items-center justify-center text-primary-foreground disabled:opacity-40 transition-opacity"
        >
          <SendHorizonal className="w-4 h-4" />
        </button>
      </div>
      <p className="text-center text-xs text-muted-foreground mt-2">
        Powered by multi-agent AI — Data from on-field sensors (Raspberry Pi)
      </p>
    </form>
  );
};
