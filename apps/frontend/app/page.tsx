import Link from "next/link";

export default function Home() {
  return (
    <main className="min-h-screen bg-slate-950 text-white px-6 py-10">
      <div className="mx-auto max-w-3xl rounded-3xl border border-slate-800 bg-slate-900/90 p-8 shadow-xl shadow-slate-900/40">
        <h1 className="text-4xl font-semibold">Worker Rights Agent</h1>
        <p className="mt-4 text-slate-300">Multilingual worker support for Bengaluru construction, gig and domestic workers.</p>
        <div className="mt-8 space-y-4">
          <Link href="/chat" className="inline-flex items-center rounded-xl bg-cyan-500 px-4 py-3 text-sm font-semibold text-slate-950 shadow-lg shadow-cyan-500/20 transition hover:bg-cyan-400">
            Start Chat
          </Link>
        </div>
      </div>
    </main>
  );
}
