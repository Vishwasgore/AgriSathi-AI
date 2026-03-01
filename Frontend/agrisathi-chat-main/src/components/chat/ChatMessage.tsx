import { Sprout, User } from "lucide-react";
import { SensorCard } from "./SensorCard";
import { AgentBadge } from "./AgentBadge";

export interface Agent {
  name: string;
  type: "weather" | "soil" | "market" | "sensor";
  summary: string;
}

export interface SensorData {
  label: string;
  value: string;
  status: "normal" | "low" | "high";
}

export interface ChatMessageData {
  id: string;
  role: "user" | "assistant";
  content: string;
  agents?: Agent[];
  sensors?: SensorData[];
  timestamp: Date;
}

interface ChatMessageProps {
  message: ChatMessageData;
}

export const ChatMessage = ({ message }: ChatMessageProps) => {
  const isUser = message.role === "user";

  return (
    <div className={`flex gap-3 animate-fade-in ${isUser ? "flex-row-reverse" : ""}`}>
      <div
        className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${
          isUser ? "bg-primary" : "bg-card shadow-soft"
        }`}
      >
        {isUser ? (
          <User className="w-4 h-4 text-primary-foreground" />
        ) : (
          <Sprout className="w-4 h-4 text-primary" />
        )}
      </div>

      <div className={`max-w-[80%] space-y-2 ${isUser ? "items-end" : ""}`}>
        <div
          className={`rounded-2xl px-4 py-3 text-[15px] leading-relaxed ${
            isUser
              ? "bg-primary text-primary-foreground rounded-tr-md"
              : "bg-card text-card-foreground shadow-soft rounded-tl-md"
          }`}
        >
          <div className="whitespace-pre-wrap">{message.content}</div>
        </div>

        {message.sensors && message.sensors.length > 0 && (
          <div className="flex flex-wrap gap-2">
            {message.sensors.map((sensor, i) => (
              <SensorCard key={i} sensor={sensor} />
            ))}
          </div>
        )}

        {message.agents && message.agents.length > 0 && (
          <div className="flex flex-wrap gap-1.5">
            {message.agents.map((agent, i) => (
              <AgentBadge key={i} agent={agent} />
            ))}
          </div>
        )}

        <span className="text-xs text-muted-foreground block">
          {message.timestamp.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
        </span>
      </div>
    </div>
  );
};
