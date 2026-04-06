import { useState } from 'react';
import { Plus, Search, Sparkles, Filter } from 'lucide-react';
import CreateTicketModal from './CreateTicketModal';

const mockTickets = [
  { id: 1, title: 'Server is dropping connections sporadically', category: 'Server', severity: 'Critical', status: 'Assigned', assignee: 'Jane D.' },
  { id: 2, title: 'How do I request paternity leave?', category: 'HR', severity: 'Low', status: 'Resolved', assignee: 'AI Assistant', auto: true },
  { id: 3, title: 'Database migration issue in prod', category: 'DB', severity: 'Critical', status: 'In Progress', assignee: 'Alex M.' },
];

export default function Tickets() {
  const [showModal, setShowModal] = useState(false);

  return (
    <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-700">
      <header className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h2 className="text-3xl font-bold flex items-center gap-3">
            Tickets <span className="bg-primary/20 text-primary px-3 py-1 rounded-full text-xs font-bold uppercase tracking-widest border border-primary/30 shadow-[0_0_15px_rgba(79,70,229,0.2)] flex items-center gap-1"><Sparkles size={12} /> AI Routed</span>
          </h2>
        </div>
        <button
          onClick={() => setShowModal(true)}
          className="bg-primary hover:bg-primaryHover text-white px-5 py-2.5 rounded-xl font-bold flex items-center justify-center gap-2 transition-all shadow-lg hover:shadow-primary/30"
        >
          <Plus size={18} /> New Ticket
        </button>
      </header>

      <div className="glass-panel overflow-hidden">
        <div className="p-4 border-b border-white/5 flex gap-4">
          <div className="relative flex-1">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-textMuted" size={18} />
            <input
              type="text"
              placeholder="Search or ask AI..."
              className="w-full bg-white/5 border border-white/10 rounded-lg pl-10 pr-4 py-2 text-sm focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary transition-all"
            />
          </div>
          <button className="px-4 py-2 bg-white/5 border border-white/10 rounded-lg flex items-center gap-2 hover:bg-white/10 transition-colors text-sm font-medium">
            <Filter size={16} /> Filter
          </button>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse">
            <thead>
              <tr className="bg-white/5 text-textMuted text-xs uppercase tracking-wider border-b border-white/5">
                <th className="p-4 font-semibold">TKT-ID</th>
                <th className="p-4 font-semibold">Title</th>
                <th className="p-4 font-semibold">Category & Severity</th>
                <th className="p-4 font-semibold">Status</th>
                <th className="p-4 font-semibold">Assignee</th>
                <th className="p-4 font-semibold text-right">Feedback</th>
              </tr>
            </thead>
            <tbody>
              {mockTickets.map((t) => (
                <tr key={t.id} className="border-b border-white/5 hover:bg-white/[0.02] transition-colors cursor-pointer group">
                  <td className="p-4 font-mono text-sm text-textMuted">#{t.id.toString().padStart(4, '0')}</td>
                  <td className="p-4 font-medium group-hover:text-primary transition-colors">{t.title}</td>
                  <td className="p-4">
                    <div className="flex gap-2">
                      <span className="px-2 py-0.5 rounded text-xs bg-white/10 border border-white/10">{t.category}</span>
                      <span className={`px-2 py-0.5 rounded text-xs border ${t.severity === 'Critical' ? 'bg-red-500/10 text-red-400 border-red-500/20' : 'bg-green-500/10 text-green-400 border-green-500/20'}`}>{t.severity}</span>
                    </div>
                  </td>
                  <td className="p-4">
                    <div className="flex items-center gap-2">
                      <div className={`w-2 h-2 rounded-full ${t.status === 'Resolved' ? 'bg-green-500 shadow-[0_0_8px_#22c55e]' : 'bg-amber-500 shadow-[0_0_8px_#f59e0b]'}`} />
                      <span className="text-sm">{t.status}</span>
                    </div>
                  </td>
                  <td className="p-4">
                    <span className={`text-sm flex items-center gap-1.5 ${t.auto ? 'text-accent font-medium' : ''}`}>
                      {t.auto && <Sparkles size={14} />} {t.assignee}
                    </span>
                  </td>
                  <td className="p-4 text-right">
                    {t.auto && t.status === 'Resolved' && (
                      <div className="flex justify-end gap-2 text-xs">
                        <button className="px-2.5 py-1 bg-white/5 hover:bg-green-500/20 hover:text-green-400 rounded-lg border border-white/10 transition-colors shadow-sm">👍 Yes</button>
                        <button className="px-2.5 py-1 bg-white/5 hover:bg-red-500/20 hover:text-red-400 rounded-lg border border-white/10 transition-colors shadow-sm">👎 No</button>
                      </div>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
      {showModal && <CreateTicketModal onClose={() => setShowModal(false)} />}
    </div>
  );
}
