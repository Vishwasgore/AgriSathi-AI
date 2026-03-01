import { Cloud, Layers, TrendingUp, Radio, Check, X, BrainCircuit } from "lucide-react";

interface AgentStatus {
  name: string;
  type: string;
  active: boolean;
  summary: string;
}

interface AgentPanelProps {
  agents: AgentStatus[];
  open: boolean;
  onClose: () => void;
}

const agentIcons: Record<string, typeof Cloud> = {
  weather: Cloud,
  soil: Layers,
  market: TrendingUp,
  sensor: Radio,
};

const agentColors: Record<string, string> = {
  weather: "bg-agent-weather/10 text-agent-weather",
  soil: "bg-agent-soil/10 text-agent-soil",
  market: "bg-agent-market/10 text-agent-market",
  sensor: "bg-agent-sensor/10 text-agent-sensor",
};

export const AgentPanel = ({ agents, open, onClose }: AgentPanelProps) => {
  if (!open) return null;

  return (
    <div className="w-80 border-l border-border bg-card h-full flex flex-col animate-slide-in-right">
      <div className="flex items-center justify-between px-4 py-3 border-b border-border">
        <div className="flex items-center gap-2">
          <BrainCircuit className="w-4 h-4 text-primary" />
          <h3 className="font-heading text-sm font-semibold text-foreground">Agent Insights</h3>
        </div>
        <button onClick={onClose} className="text-muted-foreground hover:text-foreground transition-colors">
          <X className="w-4 h-4" />
        </button>
      </div>

      <div className="flex-1 overflow-y-auto p-4 space-y-3">
        {agents.map((agent, i) => {
          const Icon = agentIcons[agent.type] || BrainCircuit;
          return (
            <div key={i} className="rounded-xl bg-background p-3 space-y-2 shadow-soft">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <div className={`w-7 h-7 rounded-lg flex items-center justify-center ${agentColors[agent.type]}`}>
                    <Icon className="w-3.5 h-3.5" />
                  </div>
                  <span className="font-medium text-sm text-foreground">{agent.name}</span>
                </div>
                {agent.active && <Check className="w-4 h-4 text-primary" />}
              </div>
              <p className="text-xs text-muted-foreground leading-relaxed">{agent.summary}</p>
            </div>
          );
        })}
      </div>

      <div className="px-4 py-3 border-t border-border">
        <p className="text-xs text-muted-foreground text-center">
          Multi-agent reasoning for transparent AI decisions
        </p>
      </div>
    </div>
  );
};
