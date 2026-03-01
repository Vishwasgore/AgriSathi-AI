import { useState, useRef, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { BrainCircuit, History, Sprout, PanelRightOpen, PanelRightClose, Leaf, AlertCircle } from "lucide-react";
import { ChatMessage, type ChatMessageData } from "@/components/chat/ChatMessage";
import { ChatInput } from "@/components/chat/ChatInput";
import { TypingIndicator } from "@/components/chat/TypingIndicator";
import { AgentPanel } from "@/components/chat/AgentPanel";
import { suggestedQueries } from "@/lib/mockData";
import { sendChatMessage, checkBackendHealth } from "@/lib/api";
import { useToast } from "@/hooks/use-toast";

const Chat = () => {
  const [messages, setMessages] = useState<ChatMessageData[]>([]);
  const [isTyping, setIsTyping] = useState(false);
  const [panelOpen, setPanelOpen] = useState(false);
  const [isConnected, setIsConnected] = useState(true);
  const scrollRef = useRef<HTMLDivElement>(null);
  const navigate = useNavigate();
  const { toast } = useToast();

  useEffect(() => {
    scrollRef.current?.scrollTo({ top: scrollRef.current.scrollHeight, behavior: "smooth" });
  }, [messages, isTyping]);

  // Check backend health on mount
  useEffect(() => {
    checkBackendHealth().then(setIsConnected);
  }, []);

  const handleSend = async (content: string) => {
    const userMsg: ChatMessageData = {
      id: Date.now().toString(),
      role: "user",
      content,
      timestamp: new Date(),
    };
    setMessages((prev) => [...prev, userMsg]);
    setIsTyping(true);

    try {
      const aiResponse = await sendChatMessage(content);
      setMessages((prev) => [...prev, aiResponse]);
      setIsConnected(true);
    } catch (error) {
      console.error("Failed to send message:", error);
      setIsConnected(false);
      toast({
        title: "Connection Error",
        description: error instanceof Error ? error.message : "Failed to connect to backend. Please check if the server is running.",
        variant: "destructive",
      });
      
      // Remove the user message if the request failed
      setMessages((prev) => prev.filter((msg) => msg.id !== userMsg.id));
    } finally {
      setIsTyping(false);
    }
  };

  const isEmpty = messages.length === 0;

  return (
    <div className="flex h-screen bg-background">
      {/* Main chat area */}
      <div className="flex-1 flex flex-col min-w-0">
        {/* Header */}
        <header className="flex items-center justify-between px-4 py-3 border-b border-border bg-card/50 backdrop-blur-sm">
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-lg gradient-primary flex items-center justify-center">
              <Leaf className="w-4 h-4 text-primary-foreground" />
            </div>
            <div>
              <h1 className="font-heading text-sm font-semibold text-foreground">AgriSathi AI</h1>
              <div className="flex items-center gap-2">
                <p className="text-xs text-muted-foreground">Multi-Agent Agricultural Intelligence</p>
                <div className={`w-2 h-2 rounded-full ${isConnected ? "bg-green-500" : "bg-red-500"}`} title={isConnected ? "Connected" : "Disconnected"} />
              </div>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <button
              onClick={() => navigate("/history")}
              className="p-2 rounded-lg text-muted-foreground hover:text-foreground hover:bg-muted transition-colors"
              title="Chat History"
            >
              <History className="w-4 h-4" />
            </button>
            <button
              onClick={() => setPanelOpen(!panelOpen)}
              className="p-2 rounded-lg text-muted-foreground hover:text-foreground hover:bg-muted transition-colors"
              title="Agent Insights"
            >
              {panelOpen ? <PanelRightClose className="w-4 h-4" /> : <PanelRightOpen className="w-4 h-4" />}
            </button>
          </div>
        </header>

        {/* Messages */}
        <div ref={scrollRef} className="flex-1 overflow-y-auto px-4 py-6">
          <div className="max-w-2xl mx-auto space-y-6">
            {isEmpty ? (
              <div className="flex flex-col items-center justify-center h-full text-center pt-20">
                <div className="w-16 h-16 rounded-2xl gradient-primary flex items-center justify-center mb-4">
                  <Sprout className="w-8 h-8 text-primary-foreground" />
                </div>
                <h2 className="font-heading text-xl font-semibold text-foreground mb-2">
                  How can I help your farm today?
                </h2>
                <p className="text-muted-foreground text-sm mb-8 max-w-md">
                  Ask me about crops, irrigation, market prices, soil health, or any farming question.
                </p>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 w-full max-w-lg">
                  {suggestedQueries.map((q) => (
                    <button
                      key={q}
                      onClick={() => handleSend(q)}
                      className="text-left px-4 py-3 rounded-xl bg-card border border-border text-sm text-foreground hover:shadow-soft transition-shadow"
                    >
                      {q}
                    </button>
                  ))}
                </div>
              </div>
            ) : (
              messages.map((msg) => <ChatMessage key={msg.id} message={msg} />)
            )}
            {isTyping && <TypingIndicator />}
          </div>
        </div>

        {/* Input */}
        <div className="px-4 py-4 max-w-2xl mx-auto w-full">
          <ChatInput onSend={handleSend} disabled={isTyping} />
        </div>
      </div>

      {/* Agent panel */}
      <AgentPanel agents={[]} open={panelOpen} onClose={() => setPanelOpen(false)} />
    </div>
  );
};

export default Chat;
