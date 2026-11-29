import React, { useEffect, useState } from 'react';

const API = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';
const roleNames = {
  SUPER_ADMIN: 'Super Admin', CAMPUS_ADMIN: 'Campus Administrator', HOD: 'Head of Department',
  FACULTY_STAFF: 'Faculty / Staff', STUDENT: 'Student', SECURITY: 'Security Personnel'
};
const modules = [
  { name: 'Classroom Information', desc: 'Rooms, laboratories, facilities and availability', icon: '▦', tag: 'Stage 4' },
  { name: 'IntelliStaff', desc: 'Staff check-in, check-out and attendance analytics', icon: '◷', tag: 'Stage 5' },
  { name: 'SmartClass AI', desc: 'Classroom sessions and student attendance', icon: '◎', tag: 'Stage 6' },
  { name: 'Latecomer Management', desc: 'Late arrivals and ID-card tracking', icon: '↗', tag: 'Stage 7' },
];

export default function App() {
  const [email, setEmail] = useState('admin@campusai.local');
  const [password, setPassword] = useState('Campus@123');
  const [token, setToken] = useState(localStorage.getItem('campusai_token') || '');
  const [user, setUser] = useState(null);
  const [summary, setSummary] = useState(null);
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  async function request(path, options = {}) {
    const response = await fetch(`${API}${path}`, {
      ...options,
      headers: { 'Content-Type': 'application/json', ...(token ? { Authorization: `Bearer ${token}` } : {}), ...(options.headers || {}) }
    });
    const data = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(data.detail || 'Request failed. Check that the backend is running.');
    return data;
  }

  async function login(event) {
    if (!result.ok) {
  const detail = data.detail;

  const message =
    typeof detail === 'string'
      ? detail
      : Array.isArray(detail)
      ? detail.map(item => item.msg || JSON.stringify(item)).join(', ')
      : JSON.stringify(detail || 'Login failed.');

  throw new Error(message);
}
    try {
      const result = await fetch(`${API}/api/auth/login`, {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password })
      });
      const data = await result.json();
      if (!result.ok) throw new Error(data.detail || 'Login failed.');
      localStorage.setItem('campusai_token', data.access_token);
      setToken(data.access_token); setUser(data.user);
    } catch (e) { setError(e.message); }
    finally { setBusy(false); }
  }

  useEffect(() => {
    if (!token) return;
    (async () => {
      try {
        const [me, stats] = await Promise.all([
          fetch(`${API}/api/auth/me`, { headers: { Authorization: `Bearer ${token}` } }).then(async r => { const d = await r.json(); if (!r.ok) throw new Error(d.detail); return d; }),
          fetch(`${API}/api/dashboard/summary`, { headers: { Authorization: `Bearer ${token}` } }).then(async r => { const d = await r.json(); if (!r.ok) throw new Error(d.detail); return d; })
        ]);
        setUser(me); setSummary(stats);
      } catch (e) { localStorage.removeItem('campusai_token'); setToken(''); setUser(null); setError('Your session expired. Please sign in again.'); }
    })();
  }, [token]);

  function logout() { localStorage.removeItem('campusai_token'); setToken(''); setUser(null); setSummary(null); setError(''); }

  if (!token || !user) return (
    <main className="login-shell">
      <section className="login-art">
        <div className="brand"><span className="brand-mark">C</span><span>CampusAI</span></div>
        <div className="art-copy">
          <div className="eyebrow">SMART CAMPUS • ONE CONNECTED PLATFORM</div>
          <h1>One campus.<br/><em>Intelligent</em> operations.</h1>
          <p>Bring classrooms, attendance and campus operations together with a secure AI-powered workspace.</p>
          <div className="art-pills"><span>Classroom insights</span><span>Smart attendance</span><span>AI assistance</span></div>
        </div>
        <div className="art-footer">CAMPUSAI MANAGEMENT SUITE <span>● SYSTEM ONLINE</span></div>
      </section>
      <section className="login-panel">
        <form className="login-card" onSubmit={login}>
          <div className="mobile-brand"><span className="brand-mark">C</span> CampusAI</div>
          <div className="eyebrow dark">WELCOME BACK</div>
          <h2>Sign in to your campus</h2>
          <p className="muted">Use your registered college account to continue.</p>
          <label>Email address</label>
          <input type="email" value={email} onChange={e => setEmail(e.target.value)} placeholder="you@college.edu" required />
          <label>Password</label>
          <input type="password" value={password} onChange={e => setPassword(e.target.value)} placeholder="Enter your password" required />
          {error && <div className="error">{error}</div>}
          <button className="primary" disabled={busy}>{busy ? 'Signing in…' : 'Sign in securely'} <span>→</span></button>
          <div className="demo-note"><strong>Demo access</strong><br/>admin@campusai.local · Campus@123</div>
          <div className="secure-note">🔒 Protected with role-based access</div>
        </form>
      </section>
    </main>
  );

  const isAdmin = ['SUPER_ADMIN', 'CAMPUS_ADMIN'].includes(user.role);
  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand"><span className="brand-mark">C</span><span>CampusAI</span></div>
        <div className="nav-label">WORKSPACE</div>
        <div className="nav-item active"><span>⌂</span> Overview</div>
        <div className="nav-label">CAMPUS MODULES</div>
        {modules.map(m => <div className="nav-item disabled" key={m.name}><span>{m.icon}</span>{m.name}<small>{m.tag}</small></div>)}
        <div className="sidebar-bottom"><div className="online-dot"/> All systems operational <small>Stage 2 foundation</small></div>
      </aside>
      <main className="main-area">
        <header className="topbar"><div><span className="crumb">Workspace</span><b> / Overview</b></div><div className="profile"><div className="avatar">{user.full_name?.[0] || 'U'}</div><div><strong>{user.full_name}</strong><small>{roleNames[user.role] || user.role}</small></div><button className="logout" onClick={logout}>Sign out ↗</button></div></header>
        <section className="welcome"><div><div className="eyebrow dark">CAMPUS OPERATIONS CENTER</div><h1>Good to see you, {user.full_name?.split(' ')[0]}.</h1><p>Your campus workspace is ready. Here is your role-based overview.</p></div><div className="date-chip">✦ &nbsp; CampusAI / Stage 02</div></section>
        {error && <div className="error">{error}</div>}
        <section className="stat-grid">
          {(isAdmin ? [
            ['Total users', summary?.total_users ?? '—', 'Registered accounts', '♙'],
            ['Active users', summary?.active_users ?? '—', 'Enabled accounts', '✓'],
            ['Departments', summary?.departments ?? '—', 'Academic units', '▤'],
            ['Access role', 'Admin', 'Campus-wide access', '⌘']
          ] : [
            ['Your role', roleNames[user.role], 'Access level', '♙'],
            ['Your department', user.department_id ? `Dept. #${user.department_id}` : 'Not assigned', 'Department mapping', '▤'],
            ['Account status', user.is_active ? 'Active' : 'Inactive', 'Login permissions', '✓'],
            ['Platform stage', '02 / 10', 'Authentication ready', '⌘']
          ]).map(([label, value, hint, icon]) => <div className="stat-card" key={label}><div className="stat-top"><span>{label}</span><i>{icon}</i></div><strong>{value}</strong><small>{hint}</small></div>)}
        </section>
        <section className="section-head"><div><div className="eyebrow dark">CONNECTED ECOSYSTEM</div><h2>Campus modules</h2><p>All four modules share one sign-in and campus database.</p></div><span className="status-pill">● &nbsp; Integrated roadmap</span></section>
        <section className="module-grid">{modules.map((m, i) => <article className="module-card" key={m.name}><div className={`module-icon icon-${i}`}>{m.icon}</div><div className="module-tag">{m.tag}</div><h3>{m.name}</h3><p>{m.desc}</p><div className="module-foot"><span>Planned development</span><span>↗</span></div></article>)}</section>
        {isAdmin && <section className="role-panel"><div><div className="eyebrow dark">USER DISTRIBUTION</div><h2>Accounts by role</h2></div><div className="role-list">{Object.entries(summary?.users_by_role || {}).map(([role, count]) => <div className="role-row" key={role}><span>{roleNames[role] || role}</span><strong>{count}</strong></div>)}</div></section>}
        <footer className="footer">CAMPUSAI • SECURE CAMPUS MANAGEMENT <span>Stage 2 · Authentication & access control</span></footer>
      </main>
    </div>
  );
}
