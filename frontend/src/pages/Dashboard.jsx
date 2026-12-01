
import React, { useState } from 'react';
import {
  Users,
  GraduationCap,
  School,
  FileClock
} from 'lucide-react';

export default function Dashboard() {
  // These are temporary demonstration values.
  // We will connect real database statistics later.
  const [stats] = useState({
    total_students: 1240,
    total_staff: 85,
    today_latecomers: 12,
    available_classrooms: 8,
    total_classrooms: 12
  });

  const cards = [
    {
      label: 'Total Students',
      val: stats.total_students,
      icon: GraduationCap,
      color: 'text-blue-600 bg-blue-100'
    },
    {
      label: 'Academic Staff',
      val: stats.total_staff,
      icon: Users,
      color: 'text-indigo-600 bg-indigo-100'
    },
    {
      label: 'Available Rooms',
      val: `${stats.available_classrooms}/${stats.total_classrooms}`,
      icon: School,
      color: 'text-emerald-600 bg-emerald-100'
    },
    {
      label: "Today's Latecomers",
      val: stats.today_latecomers,
      icon: FileClock,
      color: 'text-rose-600 bg-rose-100'
    }
  ];

  return (
    <div className="p-8">
      <h2 className="text-2xl font-bold text-slate-800 mb-2">
        Real-Time Campus Dashboard
      </h2>

      <p className="text-sm text-slate-500 mb-6">
        Campus overview and management statistics
      </p>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        {cards.map((card, index) => {
          const Icon = card.icon;

          return (
            <div
              key={index}
              className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm flex items-center gap-4"
            >
              <div className={`p-3 rounded-xl ${card.color}`}>
                <Icon className="h-6 w-6" />
              </div>

              <div>
                <p className="text-sm font-medium text-slate-500">
                  {card.label}
                </p>

                <p className="text-2xl font-extrabold text-slate-900 mt-1">
                  {card.val}
                </p>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
