
import {
  LayoutDashboard,
  CheckSquare,
  CalendarDays,
  Brain,
  Settings,
  Plus,
  Search,
  Bell,
  ArrowUp,
  Clock,
  Circle,
  Sparkles,
} from "lucide-react";

import "./App.css";

function App() {
  return (
    <div className="app-container">
      {/* Sidebar */}
      <aside className="sidebar">
        <div className="logo">
          <div className="logo-icon">
            <Brain size={22} />
          </div>
          <span>LifeInbox</span>
        </div>

        <div className="nav-section">
          <p className="nav-label">WORKSPACE</p>

          <button className="nav-item active">
            <LayoutDashboard size={18} />
            Dashboard
          </button>

          <button className="nav-item">
            <CheckSquare size={18} />
            My Tasks
          </button>

          <button className="nav-item">
            <CalendarDays size={18} />
            My Plans
          </button>
        </div>

        <div className="sidebar-bottom">
          <button className="nav-item">
            <Settings size={18} />
            Settings
          </button>

          <div className="profile">
            <div className="avatar">J</div>
            <div>
              <p className="profile-name">My Workspace</p>
              <p className="profile-subtitle">Personal planner</p>
            </div>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="main-content">
        <header className="topbar">
          <div className="breadcrumb">
            Workspace <span>/</span> Dashboard
          </div>

          <div className="topbar-actions">
            <button className="icon-button">
              <Search size={19} />
            </button>

            <button className="icon-button">
              <Bell size={19} />
            </button>

            <div className="avatar">J</div>
          </div>
        </header>

        <div className="dashboard">
          <section className="welcome-section">
            <div>
              <p className="eyebrow">YOUR PERSONAL AI PLANNER</p>
              <h1>Make progress, one day at a time.</h1>
              <p className="welcome-subtitle">
                Organize your goals, tasks and plans in one place.
              </p>
            </div>

            <button className="primary-button">
              <Plus size={18} />
              Add task
            </button>
          </section>

          {/* Goal Input */}
          <section className="goal-card">
            <div className="goal-card-heading">
              <div className="sparkle-icon">
                <Sparkles size={20} />
              </div>

              <div>
                <h2>What would you like to accomplish?</h2>
                <p>
                  Tell LifeInbox your goal. We'll help you turn it
                  into an actionable plan.
                </p>
              </div>
            </div>

            <div className="goal-input">
              <input
                type="text"
                placeholder="e.g. Prepare for an AI Engineer interview next weekend"
              />

              <button className="send-button">
                <ArrowUp size={20} />
              </button>
            </div>

            <div className="goal-suggestions">
              <span>Try:</span>
              <button>Learn AWS fundamentals</button>
              <button>Plan my weekend</button>
              <button>Build a portfolio project</button>
            </div>
          </section>

          {/* Stats */}
          <section className="stats-grid">
            <div className="stat-card">
              <p className="stat-label">Tasks today</p>
              <h2>4</h2>
              <p className="stat-caption">2 completed</p>
            </div>

            <div className="stat-card">
              <p className="stat-label">Active goals</p>
              <h2>3</h2>
              <p className="stat-caption">Across 2 plans</p>
            </div>

            <div className="stat-card">
              <p className="stat-label">Completion</p>
              <h2>68%</h2>
              <p className="stat-caption">This week</p>
            </div>
          </section>

          {/* Tasks */}
          <section className="tasks-section">
            <div className="section-heading">
              <div>
                <h2>Today's tasks</h2>
                <p>Stay focused on what matters.</p>
              </div>

              <button className="text-button">
                View all
              </button>
            </div>

            <div className="task-list">
              <div className="task-row completed">
                <Circle size={19} />
                <div className="task-details">
                  <p>Review Python fundamentals</p>
                  <span>AI Interview Preparation</span>
                </div>
                <span className="task-time">9:00 AM</span>
              </div>

              <div className="task-row">
                <Circle size={19} />
                <div className="task-details">
                  <p>Practice FastAPI questions</p>
                  <span>AI Interview Preparation</span>
                </div>
                <span className="task-time">
                  <Clock size={14} />
                  11:00 AM
                </span>
              </div>

              <div className="task-row">
                <Circle size={19} />
                <div className="task-details">
                  <p>Study RAG architecture</p>
                  <span>AI Interview Preparation</span>
                </div>
                <span className="task-time">
                  <Clock size={14} />
                  2:00 PM
                </span>
              </div>

              <div className="task-row">
                <Circle size={19} />
                <div className="task-details">
                  <p>Review LangGraph concepts</p>
                  <span>AI Interview Preparation</span>
                </div>
                <span className="task-time">
                  <Clock size={14} />
                  4:00 PM
                </span>
              </div>
            </div>
          </section>
        </div>
      </main>
    </div>
  );
}

export default App;
