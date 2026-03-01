import { Sprout } from "lucide-react";

export const TypingIndicator = () => (
  <div className="flex gap-3 animate-fade-in">
    <div className="flex-shrink-0 w-8 h-8 rounded-full bg-card shadow-soft flex items-center justify-center">
      <Sprout className="w-4 h-4 text-primary" />
    </div>
    <div className="bg-card rounded-2xl rounded-tl-md px-4 py-3 shadow-soft">
      <div className="flex gap-1.5 items-center">
        <div className="w-2 h-2 rounded-full bg-primary animate-pulse-dot" />
        <div className="w-2 h-2 rounded-full bg-primary animate-pulse-dot [animation-delay:0.2s]" />
        <div className="w-2 h-2 rounded-full bg-primary animate-pulse-dot [animation-delay:0.4s]" />
      </div>
    </div>
  </div>
);
