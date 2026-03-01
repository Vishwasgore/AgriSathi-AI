import { useNavigate } from "react-router-dom";
import { Sprout, ArrowRight, Cloud, Layers, TrendingUp, Radio, MessageSquare, BrainCircuit, Leaf } from "lucide-react";
import heroIllustration from "@/assets/hero-illustration.png";

const agents = [
  { icon: Cloud, name: "Weather Agent", desc: "Real-time weather & forecast analysis", color: "text-agent-weather" },
  { icon: Layers, name: "Soil Health Agent", desc: "Soil moisture, pH & nutrient tracking", color: "text-agent-soil" },
  { icon: TrendingUp, name: "Market Agent", desc: "Live crop prices & market trends", color: "text-agent-market" },
  { icon: Radio, name: "Sensor Agent", desc: "On-field IoT sensor data processing", color: "text-agent-sensor" },
];

const Index = () => {
  const navigate = useNavigate();

  return (
    <div className="min-h-screen bg-background">
      {/* Nav */}
      <nav className="flex items-center justify-between px-6 py-4 max-w-6xl mx-auto">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 rounded-lg gradient-primary flex items-center justify-center">
            <Leaf className="w-4 h-4 text-primary-foreground" />
          </div>
          <span className="font-heading font-semibold text-foreground">AgriSathi AI</span>
        </div>
        <button
          onClick={() => navigate("/chat")}
          className="px-4 py-2 rounded-xl gradient-primary text-primary-foreground font-medium text-sm hover:opacity-90 transition-opacity"
        >
          Open Chat
        </button>
      </nav>

      {/* Hero */}
      <section className="gradient-hero px-6 pt-16 pb-12">
        <div className="max-w-6xl mx-auto grid lg:grid-cols-2 gap-12 items-center">
          <div className="space-y-6">
            <div className="inline-flex items-center gap-2 bg-primary/10 text-primary rounded-full px-3 py-1 text-xs font-medium">
              <BrainCircuit className="w-3.5 h-3.5" />
              Multi-Agent AI System
            </div>
            <h1 className="font-heading text-4xl sm:text-5xl font-bold text-foreground leading-tight">
              Ask. Analyze. Act.
              <br />
              <span className="text-primary">Smarter Farming</span> with AI.
            </h1>
            <p className="text-lg text-muted-foreground max-w-md leading-relaxed">
              An AI chatbot powered by multiple intelligent agents that collaborate to give you the best farming advice — from soil to market.
            </p>
            <div className="flex flex-wrap gap-3">
              <button
                onClick={() => navigate("/chat")}
                className="inline-flex items-center gap-2 px-6 py-3 rounded-xl gradient-primary text-primary-foreground font-semibold text-sm shadow-elevated hover:opacity-90 transition-opacity"
              >
                <MessageSquare className="w-4 h-4" />
                Start Chatting with AgriSathi AI
                <ArrowRight className="w-4 h-4" />
              </button>
            </div>
          </div>
          <div className="hidden lg:block">
            <img
              src={heroIllustration}
              alt="AgriSathi AI workflow showing farmer chatting with AI agents for weather, soil, and market intelligence"
              className="w-full rounded-2xl shadow-elevated"
            />
          </div>
        </div>
      </section>

      {/* Agents */}
      <section className="px-6 py-16">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-10">
            <h2 className="font-heading text-2xl font-bold text-foreground mb-2">
              Powered by Specialized AI Agents
            </h2>
            <p className="text-muted-foreground text-sm max-w-md mx-auto">
              Multiple agents collaborate behind every response to give you accurate, data-driven farming advice.
            </p>
          </div>
          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
            {agents.map((a) => (
              <div key={a.name} className="bg-card rounded-2xl p-5 shadow-soft border border-border hover:shadow-elevated transition-shadow">
                <a.icon className={`w-8 h-8 ${a.color} mb-3`} />
                <h3 className="font-heading text-sm font-semibold text-foreground mb-1">{a.name}</h3>
                <p className="text-xs text-muted-foreground leading-relaxed">{a.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How it works */}
      <section className="px-6 py-12 bg-card/50">
        <div className="max-w-6xl mx-auto text-center">
          <h2 className="font-heading text-2xl font-bold text-foreground mb-8">How It Works</h2>
          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 sm:gap-8">
            {[
              { icon: MessageSquare, label: "Ask your question" },
              { icon: BrainCircuit, label: "Agents collaborate" },
              { icon: Sprout, label: "Get smart advice" },
            ].map((step, i) => (
              <div key={step.label} className="flex items-center gap-4">
                <div className="flex flex-col items-center gap-2">
                  <div className="w-12 h-12 rounded-2xl bg-primary/10 flex items-center justify-center">
                    <step.icon className="w-5 h-5 text-primary" />
                  </div>
                  <span className="text-sm font-medium text-foreground">{step.label}</span>
                </div>
                {i < 2 && <ArrowRight className="w-4 h-4 text-muted-foreground hidden sm:block" />}
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="px-6 py-8 text-center">
        <p className="text-xs text-muted-foreground">
          AgriSathi AI — Final Year Engineering Project • Multi-Agent Agricultural Intelligence System
        </p>
      </footer>
    </div>
  );
};

export default Index;
