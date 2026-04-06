import { useState } from 'react';
import { X, Sparkles, Send } from 'lucide-react';

export default function CreateTicketModal({ onClose }: { onClose: () => void }) {
  const [loading, setLoading] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setTimeout(() => {
      setLoading(false);
      onClose();
    }, 1500); // Mock API call
  };

  return (
    <div className="fixed inset-0 bg-black/60 backdrop-blur-sm z-50 flex items-center justify-center p-4 animate-in fade-in duration-300">
      <div className="bg-surface border border-white/10 rounded-2xl w-full max-w-xl shadow-2xl overflow-hidden relative slide-in-from-bottom-8">
        {/* Glow effect */}
        <div className="absolute top-0 inset-x-0 h-px bg-gradient-to-r from-transparent via-primary to-transparent opacity-50" />
        
        <div className="p-6 border-b border-white/5 flex justify-between items-center bg-white/[0.02]">
          <h3 className="text-xl font-bold flex items-center gap-2">
            Submit Ticket
          </h3>
          <button onClick={onClose} className="p-2 hover:bg-white/10 rounded-lg transition-colors text-textMuted hover:text-white">
            <X size={20} />
          </button>
        </div>
        
        <form onSubmit={handleSubmit} className="p-6 space-y-5">
          <div>
            <label className="block text-sm font-medium text-textMuted mb-1.5">User Email</label>
            <input required type="email" placeholder="employee@company.com" className="w-full bg-black/20 border border-white/10 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary transition-all" />
          </div>
          <div>
            <label className="block text-sm font-medium text-textMuted mb-1.5">Subject</label>
            <input required type="text" placeholder="Briefly describe the issue..." className="w-full bg-black/20 border border-white/10 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary transition-all" />
          </div>
          <div>
            <label className="block text-sm font-medium text-textMuted mb-1.5 flex justify-between">
              <span>Description</span>
              <span className="flex items-center gap-1 text-primary text-xs"><Sparkles size={12}/> AI will analyze this</span>
            </label>
            <textarea required rows={5} placeholder="Provide as much detail as possible..." className="w-full bg-black/20 border border-white/10 rounded-xl px-4 py-3 text-sm resize-none focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary transition-all"></textarea>
          </div>
          
          <div className="pt-4 flex justify-end gap-3">
            <button type="button" onClick={onClose} className="px-5 py-2.5 rounded-xl font-medium text-textMuted hover:bg-white/5 transition-colors">
              Cancel
            </button>
            <button disabled={loading} type="submit" className="bg-primary hover:bg-primaryHover text-white px-6 py-2.5 rounded-xl font-bold flex items-center gap-2 transition-all shadow-lg hover:shadow-primary/30 disabled:opacity-70 disabled:cursor-not-allowed">
              {loading ? (
                <div className="flex bg-white/20 h-5 w-5 rounded-full animate-spin border-2 border-white/30 border-t-white" />
              ) : (
                <><Send size={18} /> Analyze & Submit</>
              )}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
