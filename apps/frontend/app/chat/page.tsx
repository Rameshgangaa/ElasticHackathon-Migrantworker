"use client";

import { useState } from "react";
import { ChatBubble } from "../../components/ChatBubble";

const languages = [
  { code: "hi", label: "Hindi" },
  { code: "kn", label: "Kannada" },
  { code: "bn", label: "Bengali" },
  { code: "or", label: "Odia" },
  { code: "ta", label: "Tamil" },
  { code: "te", label: "Telugu" },
  { code: "en", label: "English" },
];

export default function ChatPage() {
  const [messages, setMessages] = useState<{ sender: "user" | "agent"; text: string }[]>([
    { sender: "agent", text: "Hello! Ask me about wages, PF, ESI, safety, or complaint steps." },
  ]);
  const [input, setInput] = useState("");
  const [language, setLanguage] = useState("hi");
  const [loading, setLoading] = useState(false);

  const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1";

  async function handleSend() {
    if (!input.trim()) return;
    const userMessage = input.trim();
    setMessages((current) => [...current, { sender: "user", text: userMessage }]);
    setInput("");
    setLoading(true);

    try {
      const response = await fetch(`${apiUrl}/query`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: "Bearer worker-token-placeholder",
        },
        body: JSON.stringify({ text: userMessage, language, location: "Bengaluru" }),
      });

      const data = await response.json();
      if (response.ok) {
        setMessages((current) => [...current, { sender: "agent", text: data.answer }]);
      } else {
        setMessages((current) => [...current, { sender: "agent", text: data.detail || "Server error" }]);
      }
    } catch (error) {
      setMessages((current) => [...current, { sender: "agent", text: "Unable to reach the service." }]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 px-4 py-6 text-white">
      <div className="mx-auto flex max-w-3xl flex-col gap-6 rounded-3xl border border-slate-800 bg-slate-900/95 p-6 shadow-2xl shadow-slate-950/40">
        <div>
          <h1 className="text-3xl font-semibold">Worker Rights Chat</h1>
          <p className="mt-2 text-slate-400">Ask about wages, PF, ESI, workplace safety, or where to complain.</p>
        </div>

        <div className="space-y-4">
          {messages.map((message, index) => (
            <ChatBubble key={index} sender={message.sender} text={message.text} />
          ))}
        </div>

        <div className="grid gap-3 rounded-3xl border border-slate-800 bg-slate-950 p-4">
          <label className="text-sm text-slate-300">Language</label>
          <select
            value={language}
            onChange={(event) => setLanguage(event.target.value)}
            className="rounded-xl border border-slate-700 bg-slate-900 px-3 py-2 text-white outline-none"
          >
            {languages.map((lang) => (
              <option key={lang.code} value={lang.code}>
                {lang.label}
              </option>
            ))}
          </select>

          <textarea
            rows={3}
            value={input}
            onChange={(event) => setInput(event.target.value)}
            placeholder="Type your question here..."
            className="min-h-[100px] resize-none rounded-3xl border border-slate-700 bg-slate-900 px-4 py-3 text-white outline-none"
          />

          <button
            onClick={handleSend}
            disabled={loading}
            className="inline-flex items-center justify-center rounded-3xl bg-cyan-500 px-5 py-3 text-sm font-semibold text-slate-950 transition hover:bg-cyan-400 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? "Sending..." : "Send"}
          </button>
        </div>
      </div>
    </main>
  );
}
