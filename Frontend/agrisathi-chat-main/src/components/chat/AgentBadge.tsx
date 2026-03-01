import { Cloud, Layers, TrendingUp, Radio, Check } from "lucide-react";
import type { Agent } from "./ChatMessage";

const agentConfig: Record<string, { icon: typeof Cloud; colorClass: string }> = {
  weather: { icon: Cloud, colorClass: "text-agent-weather" },
  soil: { icon: Layers, colorClass: "text-agent-soil" },
  market: { icon: TrendingUp, colorClass: "text-agent-market" },
  sensor: { icon: Radio, colorClass: "text-agent-sensor" },
};

interface AgentBadgeProps {
  agent: Agent;
}

export const AgentBadge = ({ agent }: AgentBadgeProps) => {
  const config = agentConfig[agent.type];
  const Icon = config.icon;

  return (
    <div className="inline-flex items-center gap-1.5 bg-card rounded-full px-2.5 py-1 text-xs shadow-soft border border-border">
      <Icon className={`w-3 h-3 ${config.colorClass}`} />
      <span className="font-medium text-foreground">{agent.name}</span>
      <Check className="w-3 h-3 text-primary" />
    </div>
  );
};
