import os

os.makedirs('ibapss-complaint-portal/css', exist_ok=True)
os.makedirs('ibapss-complaint-portal/js', exist_ok=True)

css_content = """/* ==========================================================================
   IBA PSS COMPLAINT PORTAL - DESIGN SYSTEM & STYLES
   ========================================================================== */
:root {
  --navy-950: #091326;
  --navy-900: #0F1E3A;
  --navy-800: #172B4D;
  --navy-700: #223D6B;
  --teal-600: #0D9488;
  --teal-500: #14B8A6;
  --teal-100: #CCFBF1;
  --teal-50: #F0FDFA;
  --amber-500: #D97706;
  --amber-100: #FEF3C7;
  --warm-white: #FAFBFD;
  --surface: #FFFFFF;
  --slate-100: #F1F5F9;
  --slate-200: #E2E8F0;
  --slate-300: #CBD5E1;
  --slate-500: #64748B;
  --slate-700: #334155;
  --slate-900: #0F172A;
  --danger-600: #DC2626;
  --danger-100: #FEE2E2;
  --success-600: #059669;
  --success-100: #D1FAE5;
  --indigo-600: #4F46E5;
  --indigo-100: #E0E7FF;
  --shadow-sm: 0 1px 3px rgba(15, 30, 58, 0.06);
  --shadow-md: 0 8px 24px -4px rgba(15, 30, 58, 0.08);
  --shadow-lg: 0 20px 35px -10px rgba(15, 30, 58, 0.14);
  --radius-md: 12px;
  --radius-lg: 18px;
  --radius-xl: 24px;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  background-color: var(--warm-white);
  color: var(--slate-900);
  line-height: 1.6;
  overflow-x: hidden;
  -webkit-font-smoothing: antialiased;
}

h1, h2, h3, h4, .font-display {
  font-family: 'Outfit', sans-serif;
  letter-spacing: -0.02em;
}

.mono {
  font-family: 'JetBrains Mono', monospace;
}

/* Boot Loader */
#boot-screen {
  position: fixed;
  inset: 0;
  background: linear-gradient(135deg, var(--navy-950) 0%, var(--navy-800) 100%);
  z-index: 9999;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: white;
  transition: opacity 0.55s ease, visibility 0.55s ease;
}
#boot-screen.hidden {
  opacity: 0;
  visibility: hidden;
  pointer-events: none;
}
.boot-logos {
  display: flex;
  align-items: center;
  gap: 20px;
  margin-bottom: 24px;
}
.boot-logo-card {
  width: 84px;
  height: 84px;
  background: white;
  border-radius: 20px;
  padding: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.35);
  animation: pulseLogo 2s infinite ease-in-out;
}
.boot-logo-card img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
}
@keyframes pulseLogo {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-6px); }
}
.boot-bar {
  width: 240px;
  height: 4px;
  background: rgba(255, 255, 255, 0.16);
  border-radius: 99px;
  overflow: hidden;
  margin-top: 18px;
}
.boot-bar-fill {
  height: 100%;
  width: 0%;
  background: linear-gradient(90deg, var(--teal-500), #38BDF8);
  animation: loadFill 0.85s cubic-bezier(0.22, 1, 0.36, 1) forwards;
}
@keyframes loadFill {
  to { width: 100%; }
}

/* Top Navigation */
.topbar {
  position: sticky;
  top: 0;
  z-index: 100;
  background: rgba(255, 255, 255, 0.94);
  backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--slate-200);
  transition: all 0.3s ease;
}
.topbar.admin-mode {
  background: var(--navy-950);
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  color: white;
}
.topbar-inner {
  max-width: 1340px;
  margin: 0 auto;
  padding: 0 24px;
  height: 76px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}
.brand-cluster {
  display: flex;
  align-items: center;
  gap: 12px;
  cursor: pointer;
  text-decoration: none;
  color: inherit;
}
.brand-emblems {
  display: flex;
  align-items: center;
  gap: 6px;
}
.brand-emblem-box {
  width: 44px;
  height: 44px;
  border-radius: 11px;
  background: #FFFFFF;
  border: 1px solid var(--slate-200);
  padding: 4px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: var(--shadow-sm);
}
.brand-emblem-box img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}
.brand-text-wrap {
  display: flex;
  flex-direction: column;
}
.brand-title {
  font-family: 'Outfit', sans-serif;
  font-weight: 800;
  font-size: 1.12rem;
  line-height: 1.15;
  color: var(--navy-900);
}
.topbar.admin-mode .brand-title {
  color: #FFFFFF;
}
.brand-subtitle {
  font-size: 0.72rem;
  font-weight: 600;
  color: var(--teal-600);
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
.topbar.admin-mode .brand-subtitle {
  color: var(--teal-500);
}

.nav-links {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
}
.nav-btn {
  border: none;
  background: transparent;
  padding: 9px 14px;
  border-radius: 10px;
  font-family: inherit;
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--slate-700);
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 7px;
  transition: all 0.2s ease;
  position: relative;
}
.nav-btn:hover {
  background: var(--slate-100);
  color: var(--navy-900);
}
.nav-btn.active {
  background: var(--teal-50);
  color: var(--teal-600);
}
.topbar.admin-mode .nav-btn {
  color: #CBD5E1;
}
.topbar.admin-mode .nav-btn:hover {
  background: rgba(255, 255, 255, 0.08);
  color: white;
}
.topbar.admin-mode .nav-btn.active {
  background: rgba(20, 184, 166, 0.2);
  color: #5EEAD4;
}
.nav-badge {
  background: var(--teal-600);
  color: white;
  font-size: 0.7rem;
  font-weight: 700;
  padding: 2px 7px;
  border-radius: 99px;
}
.nav-badge.amber {
  background: var(--amber-500);
}
.nav-cta {
  background: var(--navy-900);
  color: white !important;
  padding: 9px 16px;
  box-shadow: var(--shadow-sm);
}
.nav-cta:hover {
  background: var(--navy-700) !important;
  transform: translateY(-1px);
}
.nav-danger {
  background: rgba(220, 38, 38, 0.12);
  color: #FCA5A5 !important;
}
.nav-danger:hover {
  background: var(--danger-600) !important;
  color: white !important;
}
.student-logout-btn {
  background: var(--danger-100);
  color: var(--danger-600) !important;
}
.student-logout-btn:hover {
  background: var(--danger-600) !important;
  color: white !important;
}

.mobile-menu-btn {
  display: none;
  background: var(--slate-100);
  border: 1px solid var(--slate-200);
  border-radius: 10px;
  padding: 8px 12px;
  cursor: pointer;
  color: var(--navy-900);
}
.topbar.admin-mode .mobile-menu-btn {
  background: rgba(255,255,255,0.1);
  border-color: rgba(255,255,255,0.2);
  color: white;
}

/* Containers & Page Transitions */
.container {
  max-width: 1320px;
  margin: 0 auto;
  padding: 32px 24px 72px;
}
.page-animate {
  animation: pageFadeIn 0.35s cubic-bezier(0.16, 1, 0.3, 1);
}
@keyframes pageFadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

/* Hero Section */
.hero-banner {
  background: linear-gradient(135deg, var(--navy-950) 0%, var(--navy-800) 58%, #114B5F 100%);
  border-radius: var(--radius-xl);
  padding: 52px 48px;
  color: white;
  position: relative;
  overflow: hidden;
  box-shadow: var(--shadow-lg);
  margin-bottom: 36px;
}
.hero-banner::before {
  content: "";
  position: absolute;
  top: -120px;
  right: -90px;
  width: 380px;
  height: 380px;
  background: radial-gradient(circle, rgba(20, 184, 166, 0.25) 0%, transparent 70%);
  pointer-events: none;
}
.hero-grid {
  display: grid;
  grid-template-columns: 1.35fr 0.85fr;
  gap: 36px;
  align-items: center;
  position: relative;
  z-index: 2;
}
.hero-pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.18);
  padding: 6px 14px;
  border-radius: 99px;
  font-size: 0.8rem;
  font-weight: 600;
  color: #5EEAD4;
  margin-bottom: 18px;
}
.hero-title {
  font-size: clamp(2rem, 3.6vw, 3.1rem);
  font-weight: 800;
  line-height: 1.12;
  margin-bottom: 16px;
}
.hero-desc {
  font-size: 1.04rem;
  color: #CBD5E1;
  max-width: 620px;
  margin-bottom: 28px;
}
.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
}
.hero-emblem-showcase {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.16);
  backdrop-filter: blur(12px);
  border-radius: var(--radius-lg);
  padding: 28px;
  text-align: center;
}
.hero-dual-logos {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 18px;
  margin-bottom: 18px;
}
.hero-logo-tile {
  width: 96px;
  height: 96px;
  background: white;
  border-radius: 18px;
  padding: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 10px 24px rgba(0, 0, 0, 0.25);
  transition: transform 0.3s ease;
}
.hero-logo-tile:hover {
  transform: translateY(-4px) scale(1.03);
}
.hero-logo-tile img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
}

/* Buttons */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 11px 20px;
  border-radius: 11px;
  font-family: inherit;
  font-size: 0.92rem;
  font-weight: 600;
  border: none;
  cursor: pointer;
  transition: all 0.2s ease;
  text-decoration: none;
}
.btn-primary {
  background: var(--teal-600);
  color: white;
  box-shadow: 0 4px 14px rgba(13, 148, 136, 0.32);
}
.btn-primary:hover {
  background: #0F766E;
  transform: translateY(-1px);
}
.btn-navy {
  background: var(--navy-900);
  color: white;
}
.btn-navy:hover {
  background: var(--navy-700);
  transform: translateY(-1px);
}
.btn-glass {
  background: rgba(255, 255, 255, 0.12);
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.24);
}
.btn-glass:hover {
  background: rgba(255, 255, 255, 0.2);
}
.btn-outline {
  background: white;
  color: var(--navy-900);
  border: 1px solid var(--slate-300);
}
.btn-outline:hover {
  background: var(--slate-100);
  border-color: var(--slate-400);
}
.btn-sm {
  padding: 7px 12px;
  font-size: 0.8rem;
  border-radius: 8px;
}
.btn-xs {
  padding: 5px 9px;
  font-size: 0.74rem;
  border-radius: 7px;
}

/* Cards & Stats */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 18px;
  margin-bottom: 36px;
}
.stat-card {
  background: var(--surface);
  border: 1px solid var(--slate-200);
  border-radius: var(--radius-lg);
  padding: 22px 24px;
  box-shadow: var(--shadow-sm);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
  position: relative;
  overflow: hidden;
}
.stat-card:hover {
  transform: translateY(-3px);
  box-shadow: var(--shadow-md);
}
.stat-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}
.stat-icon {
  width: 42px;
  height: 42px;
  border-radius: 11px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.15rem;
}
.stat-value {
  font-family: 'Outfit', sans-serif;
  font-size: 2rem;
  font-weight: 800;
  color: var(--navy-900);
  line-height: 1.1;
}
.stat-label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--slate-500);
  margin-top: 4px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 20px;
  gap: 16px;
  flex-wrap: wrap;
}
.section-title {
  font-size: 1.48rem;
  font-weight: 700;
  color: var(--navy-900);
}
.section-sub {
  font-size: 0.92rem;
  color: var(--slate-500);
}

/* Category Grid */
.category-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(275px, 1fr));
  gap: 18px;
  margin-bottom: 42px;
}
.category-card {
  background: var(--surface);
  border: 1px solid var(--slate-200);
  border-radius: var(--radius-lg);
  padding: 22px;
  cursor: pointer;
  transition: all 0.25s ease;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  box-shadow: var(--shadow-sm);
}
.category-card:hover {
  border-color: var(--teal-500);
  transform: translateY(-4px);
  box-shadow: var(--shadow-md);
}
.cat-icon-box {
  width: 46px;
  height: 46px;
  border-radius: 12px;
  background: var(--teal-50);
  color: var(--teal-600);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.25rem;
  margin-bottom: 14px;
  transition: all 0.25s ease;
}
.category-card:hover .cat-icon-box {
  background: var(--navy-900);
  color: white;
}
.cat-title {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--navy-900);
  margin-bottom: 6px;
}
.cat-desc {
  font-size: 0.85rem;
  color: var(--slate-500);
  margin-bottom: 16px;
}
.cat-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 12px;
  border-top: 1px solid var(--slate-100);
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--teal-600);
}

/* Status Badges */
.badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 11px;
  border-radius: 99px;
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.01em;
  white-space: nowrap;
}
.badge-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
}
.status-Submitted { background: #E0F2FE; color: #0369A1; }
.status-Submitted .badge-dot { background: #0284C7; }
.status-UnderReview { background: #FEF3C7; color: #B45309; }
.status-UnderReview .badge-dot { background: #D97706; }
.status-InProgress { background: #EDE9FE; color: #6D28D9; }
.status-InProgress .badge-dot { background: #7C3AED; }
.status-Resolved { background: #D1FAE5; color: #047857; }
.status-Resolved .badge-dot { background: #059669; }
.status-Closed { background: #F1F5F9; color: #475569; }
.status-Closed .badge-dot { background: #64748B; }

/* Panel & Forms */
.panel {
  background: var(--surface);
  border: 1px solid var(--slate-200);
  border-radius: var(--radius-lg);
  padding: 26px;
  box-shadow: var(--shadow-sm);
}
.form-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 18px;
}
.form-group {
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.form-group.full {
  grid-column: 1 / -1;
}
label {
  font-size: 0.84rem;
  font-weight: 700;
  color: var(--navy-900);
}
input, select, textarea {
  width: 100%;
  padding: 11px 14px;
  border-radius: 10px;
  border: 1px solid var(--slate-300);
  font-family: inherit;
  font-size: 0.92rem;
  color: var(--slate-900);
  background: #FFFFFF;
  transition: border-color 0.2s, box-shadow 0.2s;
}
input:focus, select:focus, textarea:focus {
  outline: none;
  border-color: var(--teal-600);
  box-shadow: 0 0 0 3px rgba(13, 148, 136, 0.14);
}
input[readonly] {
  background: var(--slate-100);
  color: var(--slate-500);
}

/* Tables */
.table-wrap {
  overflow-x: auto;
  border-radius: 14px;
  border: 1px solid var(--slate-200);
  background: white;
}
table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
}
th {
  background: var(--slate-100);
  padding: 13px 16px;
  font-size: 0.78rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--slate-700);
  border-bottom: 1px solid var(--slate-200);
}
td {
  padding: 14px 16px;
  font-size: 0.88rem;
  border-bottom: 1px solid var(--slate-100);
  vertical-align: middle;
}
tr:hover td {
  background: #F8FAFC;
}

/* Kanban Status Blocks (Admin Live Shifting) */
.kanban-board {
  display: grid;
  grid-template-columns: repeat(5, minmax(250px, 1fr));
  gap: 16px;
  overflow-x: auto;
  padding-bottom: 12px;
}
.kanban-col {
  background: var(--slate-100);
  border: 1px solid var(--slate-200);
  border-radius: 16px;
  padding: 14px;
  min-height: 430px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  transition: background 0.2s ease, border-color 0.2s ease;
}
.kanban-col.drag-over {
  background: var(--teal-50);
  border-color: var(--teal-500);
}
.kanban-col-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 10px;
  border-bottom: 2px solid var(--slate-200);
}
.kanban-col-title {
  font-family: 'Outfit', sans-serif;
  font-weight: 700;
  font-size: 0.92rem;
  color: var(--navy-900);
  display: flex;
  align-items: center;
  gap: 7px;
}
.kanban-count {
  background: white;
  border: 1px solid var(--slate-200);
  color: var(--navy-900);
  font-weight: 800;
  font-size: 0.78rem;
  padding: 2px 9px;
  border-radius: 99px;
}
.kanban-card {
  background: white;
  border: 1px solid var(--slate-200);
  border-radius: 13px;
  padding: 14px;
  box-shadow: var(--shadow-sm);
  cursor: pointer;
  transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
  animation: blockPop 0.3s ease;
}
@keyframes blockPop {
  from { opacity: 0; transform: scale(0.96); }
  to { opacity: 1; transform: scale(1); }
}
.kanban-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
  border-color: var(--teal-500);
}
.kanban-card-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}
.kanban-card-title {
  font-weight: 700;
  font-size: 0.88rem;
  color: var(--navy-900);
  margin-bottom: 6px;
  line-height: 1.35;
}
.kanban-card-meta {
  font-size: 0.76rem;
  color: var(--slate-500);
  margin-bottom: 10px;
}
.kanban-shift-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 6px;
  padding-top: 9px;
  border-top: 1px dashed var(--slate-200);
}

/* Timeline */
.timeline {
  position: relative;
  padding-left: 28px;
  display: flex;
  flex-direction: column;
  gap: 18px;
}
.timeline::before {
  content: "";
  position: absolute;
  left: 9px;
  top: 6px;
  bottom: 6px;
  width: 2px;
  background: var(--slate-200);
}
.timeline-item {
  position: relative;
}
.timeline-dot {
  position: absolute;
  left: -24px;
  top: 4px;
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: var(--teal-600);
  border: 2px solid white;
  box-shadow: 0 0 0 2px var(--teal-500);
}

/* Modals */
.modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(9, 19, 38, 0.65);
  backdrop-filter: blur(5px);
  z-index: 500;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  animation: fadeIn 0.2s ease;
}
.modal-card {
  background: white;
  border-radius: var(--radius-xl);
  max-width: 780px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  padding: 30px;
  box-shadow: var(--shadow-lg);
  position: relative;
}

/* Toast Notification */
#toast-container {
  position: fixed;
  bottom: 24px;
  right: 24px;
  z-index: 1200;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.toast {
  background: var(--navy-900);
  color: white;
  padding: 13px 18px;
  border-radius: 12px;
  font-size: 0.88rem;
  font-weight: 600;
  box-shadow: var(--shadow-lg);
  border-left: 4px solid var(--teal-500);
  display: flex;
  align-items: center;
  gap: 10px;
  animation: slideLeft 0.3s ease;
}
@keyframes slideLeft {
  from { opacity: 0; transform: translateX(24px); }
  to { opacity: 1; transform: translateX(0); }
}

/* Footer */
.site-footer {
  background: var(--navy-950);
  color: #CBD5E1;
  padding: 48px 24px 28px;
  margin-top: 64px;
}
.footer-inner {
  max-width: 1320px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: 1.5fr 1fr 1fr;
  gap: 36px;
  padding-bottom: 32px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.footer-bottom {
  max-width: 1320px;
  margin: 20px auto 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
  font-size: 0.82rem;
  color: #94A3B8;
}

/* Charts */
.bar-chart-row {
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin-bottom: 14px;
}
.bar-track {
  width: 100%;
  height: 10px;
  background: var(--slate-100);
  border-radius: 99px;
  overflow: hidden;
}
.bar-fill {
  height: 100%;
  background: linear-gradient(90deg, var(--navy-800), var(--teal-600));
  border-radius: 99px;
  transition: width 0.5s ease;
}

@media (max-width: 960px) {
  .hero-grid { grid-template-columns: 1fr; }
  .footer-inner { grid-template-columns: 1fr; }
  .form-grid { grid-template-columns: 1fr; }
  .mobile-menu-btn { display: inline-flex; }
  .nav-links {
    display: none;
    position: absolute;
    top: 76px;
    left: 0;
    right: 0;
    background: white;
    padding: 16px 24px;
    border-bottom: 1px solid var(--slate-200);
    flex-direction: column;
    align-items: stretch;
  }
  .topbar.admin-mode .nav-links {
    background: var(--navy-950);
    border-color: rgba(255,255,255,0.1);
  }
  .nav-links.open { display: flex; }
}
"""

with open('ibapss-complaint-portal/css/styles.css', 'w', encoding='utf-8') as f:
    f.write(css_content)

print("CSS written successfully.")