
import React, { useContext, useState } from 'react';
import { AuthContext, AuthProvider } from './context/AuthContext';

import Login from './pages/Login';
import Sidebar from './components/Sidebar';
import Dashboard from './pages/Dashboard';
import ClassroomManager from './pages/ClassroomManager';
import LatecomerDesk from './pages/LatecomerDesk';
import CampusAIAssistant from './pages/CampusAIAssistant';

function MainAppShell() {
  const { token } = useContext(AuthContext);
  const [activeTab, setActiveTab] = useState('dashboard');

  if (!token) {
    return <Login />;
  }

  return (
    <div className="flex min-h-screen bg-slate-50">
      <Sidebar
        activeTab={activeTab}
        setActiveTab={setActiveTab}
      />

      <main className="flex-1 overflow-y-auto">
        {activeTab === 'dashboard' && <Dashboard />}
        {activeTab === 'classrooms' && <ClassroomManager />}
        {activeTab === 'latecomers' && <LatecomerDesk />}
        {activeTab === 'agent' && <CampusAIAssistant />}
      </main>
    </div>
  );
}

export default function App() {
  return (
    <AuthProvider>
      <MainAppShell />
    </AuthProvider>
  );
}
