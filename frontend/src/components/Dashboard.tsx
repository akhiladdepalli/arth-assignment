import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, CartesianGrid } from 'recharts';
import { Activity, CheckCircle2, CopyPlus, AlertOctagon } from 'lucide-react';

const mockChartData = [
  { name: 'Engineering', load: 12 },
  { name: 'HR', load: 5 },
  { name: 'IT', load: 8 },
  { name: 'Legal', load: 2 },
  { name: 'Marketing', load: 3 },
];

export default function Dashboard() {
  return (
    <div className="space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-700">
      <header>
        <h2 className="text-3xl font-bold">Analytics Overview</h2>
        <p className="text-textMuted mt-1">Real-time insights across your AI resolving capabilities</p>
      </header>

      {/* KPI Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {[
          { label: 'Total Tickets', value: '142', icon: Activity, color: 'text-blue-400' },
          { label: 'Auto-Resolved', value: '45+', icon: CheckCircle2, color: 'text-green-400' },
          { label: 'Open High Prio', value: '12', icon: AlertOctagon, color: 'text-red-400' },
          { label: 'New Today', value: '28', icon: CopyPlus, color: 'text-primary' },
        ].map((stat, i) => (
          <div key={i} className="glass-panel p-6 flex flex-col hover:-translate-y-1 transition-transform duration-300">
            <div className={`w-12 h-12 rounded-xl bg-white/5 flex items-center justify-center mb-4 ${stat.color}`}>
              <stat.icon size={26} />
            </div>
            <span className="text-3xl font-black">{stat.value}</span>
            <span className="text-textMuted text-sm font-medium mt-1">{stat.label}</span>
          </div>
        ))}
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="glass-panel p-6">
          <h3 className="text-xl font-bold mb-6">Department Load</h3>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={mockChartData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#ffffff10" vertical={false} />
                <XAxis dataKey="name" stroke="#94A3B8" tick={{fill: '#94A3B8'}} axisLine={false} tickLine={false} />
                <YAxis stroke="#94A3B8" tick={{fill: '#94A3B8'}} axisLine={false} tickLine={false} />
                <Tooltip cursor={{fill: '#ffffff05'}} contentStyle={{backgroundColor: '#151b2b', borderColor: '#ffffff20', borderRadius: '8px'}} />
                <Bar dataKey="load" fill="#4F46E5" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
        <div className="glass-panel p-6">
           <h3 className="text-xl font-bold mb-6">AI Resolution Rate</h3>
           <div className="h-64 flex items-center justify-center">
             <div className="relative w-48 h-48 rounded-full border-8 border-surface flex items-center justify-center">
                <div className="absolute inset-0 rounded-full border-8 border-primary border-t-accent" style={{transform: "rotate(45deg)"}}></div>
                <div className="text-center">
                  <div className="text-4xl font-black text-transparent bg-clip-text bg-gradient-to-br from-white to-gray-400">82%</div>
                  <div className="text-xs text-textMuted mt-1 uppercase tracking-wider font-bold">Success</div>
                </div>
             </div>
           </div>
        </div>
      </div>
    </div>
  );
}
