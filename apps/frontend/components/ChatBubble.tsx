import React from "react";

interface ChatBubbleProps {
  text: string;
  sender: "user" | "agent";
}

export function ChatBubble({ text, sender }: ChatBubbleProps) {
  const isUser = sender === "user";
  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"}`}>
      <div
        className={`max-w-[80%] rounded-3xl px-4 py-3 text-sm leading-6 shadow-sm ${
          isUser ? "bg-cyan-500 text-slate-950" : "bg-slate-800 text-slate-100"
        }`}
      >
        {text}
      </div>
    </div>
  );
}
