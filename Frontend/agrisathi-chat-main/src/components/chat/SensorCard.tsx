import { Cpu } from "lucide-react";
import type { SensorData } from "./ChatMessage";

interface SensorCardProps {
  sensor: SensorData;
}

const statusColor: Record<string, string> = {
  normal: "text-primary",
  low: "text-accent",
  high: "text-destructive",
};

export const SensorCard = ({ sensor }: SensorCardProps) => (
  <div className="inline-flex items-center gap-2 bg-muted rounded-lg px-3 py-2 text-sm shadow-soft">
    <Cpu className="w-3.5 h-3.5 text-agent-sensor" />
    <span className="text-muted-foreground">{sensor.label}:</span>
    <span className={`font-semibold ${statusColor[sensor.status]}`}>
      {sensor.value}
    </span>
    <span className="text-xs text-muted-foreground capitalize">({sensor.status})</span>
  </div>
);
