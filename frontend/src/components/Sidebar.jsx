
import React, { useContext } from 'react';
import { AuthContext } from '../context/AuthContext';

import {
  LayoutDashboard,
  KeyRound,
  Clock,
  LogOut,
  MessageSquare
} from 'lucide-react';

export default function Sidebar({ activeTab, setActiveTab }) {
  const { user, logout } = useContext(AuthContext);

  const menuItems = [
    {
      id: 'dashboard',
      label: 'Overview',
      icon: LayoutDashboard,
      roles: ['SUPER_ADMIN', 'CAMPUS_ADMIN', 'HOD', 'FACULTY_STAFF']
    },
    {
      id: 'classrooms',
      label: 'Classrooms',
      icon: KeyRound,
      roles: [
        'SUPER_ADMIN',
        'CAMPUS_ADMIN',
        'HOD',
        'FACULTY_STAFF',
        'STUDENT'
      ]
    },
    {
      id: 'latecomers',
      label: 'Latecomer Desk',
      icon: Clock,
      roles: ['SUPER_ADMIN', 'CAMPUS_ADMIN', 'SECURITY_PERSONNEL']
    },
    {
      id: 'agent',
      label: 'CampusAI Agent',
      icon: MessageSquare,
      roles: [
        'SUPER_ADMIN',
        'CAMPUS_ADMIN',
        'HOD',
        'FACULTY_STAFF',
        'STUDENT'
      ]
    }
  ];

  const visibleItems = menuItems.filter((item) =>
    item.roles.includes(user?.role)
  );

  return (
    <aside className="flex min-h-screen w-64 flex-col bg-slate-900 text-white">
      <div className="border-b border-slate-700 p-6">
        <h1 className="text-2xl font-bold text-blue-400">
          CampusAI
        </h1>
        <p className="mt-1 text-xs text-slate-400">
          Smart Campus Management
        </p>
      </div>

      <div className="flex-1 p-4">
        <p className="mb-4 px-3 text-xs font-semibold uppercase tracking-wider text-slate-500">
          Main Menu
        </p>

        <nav className="space-y-2">
          {visibleItems.map((item) => {
            const Icon = item.icon;

            return (
              <button
                key={item.id}
                onClick={() => setActiveTab(item.id)}
                className={`flex w-full items-center gap-3 rounded-lg px-4 py-3 text-left text-sm transition ${
                  activeTab === item.id
                    ? 'bg-blue-600 text-white'
                    : 'text-slate-300 hover:bg-slate-800'
                }`}
              >
                <Icon size={19} />
                <span>{item.label}</span>
              </button>
            );
          })}
        </nav>
      </div>

      <div className="border-t border-slate-700 p-4">
        <p className="mb-3 truncate px-3 text-sm text-slate-300">
          {user?.fullName || 'Campus User'}
        </p>

        <button
          onClick={logout}
          className="flex w-full items-center gap-3 rounded-lg px-4 py-3 text-sm text-red-300 hover:bg-slate-800"
        >
          <LogOut size={19} />
          <span>Logout</span>
        </button>
      </div>
    </aside>
  );
}
