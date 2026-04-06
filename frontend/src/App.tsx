import { useState } from 'react';
import { LayoutDashboard, Ticket as TicketIcon, Users, Settings } from 'lucide-react';
import Dashboard from './components/Dashboard';
import Tickets from './components/Tickets';

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');

  return (
    <div className="flex bg-background min-h-screen text-textMain font-sans selection:bg-primary/30">
      {/* Sidebar */}
      <aside className="w-20 md:w-64 border-r border-white/5 bg-surface/50 backdrop-blur flex flex-col items-center md:items-start overflow-hidden transition-all duration-300">
        <div className="p-4 md:p-6 w-full flex items-center justify-center md:justify-start space-x-3 border-b border-white/5 shadow-sm">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-primary to-accent flex items-center justify-center shadow-lg shadow-primary/20">
            <TicketIcon size={24} className="text-white relative z-10" />
            <div className="absolute inset-0 bg-white/20 rounded-xl blur animate-pulse" />
          </div>
          <h1 className="text-xl font-bold tracking-tight hidden md:block bg-clip-text text-transparent bg-gradient-to-r from-white to-gray-400">GenTicket</h1>
        </div>

        <nav className="flex-1 w-full pt-8 px-2 md:px-4 space-y-2">
          {[
            { id: 'dashboard', label: 'Dashboard', icon: LayoutDashboard },
            { id: 'tickets', label: 'Tickets', icon: TicketIcon },
            { id: 'directory', label: 'Directory', icon: Users },
          ].map((item) => (
            <button
              key={item.id}
              onClick={() => setActiveTab(item.id)}
              className={`w-full flex items-center justify-center md:justify-start px-3 py-3 rounded-xl transition-all duration-300 group relative ${activeTab === item.id ? 'bg-primary/10 text-primary' : 'text-textMuted hover:bg-white/5 hover:text-white'}`}
            >
              {activeTab === item.id && (
                <div className="absolute left-0 top-1/2 -translate-y-1/2 w-1.5 h-8 bg-primary rounded-r-full shadow-[0_0_10px_#4F46E5]" />
              )}
              <item.icon size={22} className={`md:mr-3 transition-transform duration-300 ${activeTab === item.id ? 'scale-110 drop-shadow-[0_0_8px_rgba(79,70,229,0.5)]' : 'group-hover:scale-110'}`} />
              <span className="hidden md:block font-medium">{item.label}</span>
            </button>
          ))}
        </nav>
      </aside>

      {/* Main Content */}
      <main className="flex-1 overflow-x-hidden relative">
        <div className="absolute top-0 right-0 w-[500px] h-[500px] bg-primary/20 blur-[120px] rounded-full pointer-events-none" />
        <div className="absolute bottom-0 left-0 w-[500px] h-[500px] bg-accent/10 blur-[120px] rounded-full pointer-events-none" />
        <div className="p-6 md:p-10 relative z-10 h-full overflow-y-auto">
          {activeTab === 'dashboard' && <Dashboard />}
          {activeTab === 'tickets' && <Tickets />}
          {activeTab === 'directory' && <div className="text-2xl font-bold">Directory Module</div>}
        </div>
      </main>
    </div>
  )
}

export default App
