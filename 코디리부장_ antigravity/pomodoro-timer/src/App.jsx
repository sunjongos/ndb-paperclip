import { useState, useEffect } from 'react'

function App() {
  const FOCUS_TIME = 25 * 60;
  const BREAK_TIME = 5 * 60;
  const DAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];

  const [timeLeft, setTimeLeft] = useState(FOCUS_TIME);
  const [isActive, setIsActive] = useState(false);
  const [sessionType, setSessionType] = useState('Focus');

  // Weekly data state
  const [weeklyStats, setWeeklyStats] = useState(() => {
    const saved = localStorage.getItem('kodari_pomodoro_stats');
    if (saved) return JSON.parse(saved);
    return { Mon: 0, Tue: 0, Wed: 0, Thu: 0, Fri: 0, Sat: 0, Sun: 0 };
  });

  useEffect(() => {
    localStorage.setItem('kodari_pomodoro_stats', JSON.stringify(weeklyStats));
  }, [weeklyStats]);

  useEffect(() => {
    let interval = null;
    if (isActive && timeLeft > 0) {
      interval = setInterval(() => {
        setTimeLeft((prev) => prev - 1);
      }, 1000);
    } else if (timeLeft === 0) {
      clearInterval(interval);
      handleSessionEnd();
    }
    return () => clearInterval(interval);
  }, [isActive, timeLeft]);

  const handleSessionEnd = () => {
    if (sessionType === 'Focus') {
      const today = DAYS[new Date().getDay()];
      setWeeklyStats(prev => ({
        ...prev,
        [today]: prev[today] + 1
      }));
    }

    const nextType = sessionType === 'Focus' ? 'Break' : 'Focus';
    setSessionType(nextType);
    setTimeLeft(nextType === 'Focus' ? FOCUS_TIME : BREAK_TIME);
    setIsActive(false);

    if (Notification.permission === "granted") {
      new Notification("Pomodoro Timer", {
        body: `${sessionType} session is over! Time for a ${nextType}.`,
      });
    } else {
      alert(`${sessionType} session is over! Time for a ${nextType}.`);
    }
  };

  const toggleTimer = () => {
    if (Notification.permission === "default") {
      Notification.requestPermission();
    }
    setIsActive(!isActive);
  };

  const resetTimer = () => {
    setIsActive(false);
    setSessionType('Focus');
    setTimeLeft(FOCUS_TIME);
  };

  const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
  };

  const maxSessions = Math.max(...Object.values(weeklyStats), 5);

  return (
    <div className="min-h-screen bg-slate-900 text-slate-100 flex flex-col items-center justify-center p-6 transition-colors duration-500 selection:bg-brand-pink/30">
      <div className="max-w-md w-full flex flex-col gap-6">
        {/* Main Timer Card */}
        <div className="bg-slate-800/40 backdrop-blur-xl rounded-[2.5rem] p-10 shadow-[0_20px_50px_rgba(0,0,0,0.5)] border border-slate-700/50 text-center relative overflow-hidden">
          <div className="absolute -top-24 -right-24 w-48 h-48 bg-brand-pink/10 blur-[80px] rounded-full"></div>

          <header className="mb-10 relative z-10">
            <h1 className="text-sm font-bold tracking-[0.3em] mb-1 uppercase text-slate-500">
              Kodari Productivity
            </h1>
            <div className="h-1 w-12 bg-brand-pink mx-auto rounded-full shadow-[0_0_10px_#ff69b4]"></div>
          </header>

          <div className="mb-8 relative z-10">
            <span className={`text-xs font-bold px-4 py-1.5 rounded-full uppercase tracking-widest transition-all duration-300 ${sessionType === 'Focus'
                ? 'bg-brand-pink/10 text-brand-pink border border-brand-pink/20'
                : 'bg-sky-500/10 text-sky-400 border border-sky-500/20'
              }`}>
              {sessionType} Mode
            </span>
          </div>

          <div className="text-[7rem] font-black mb-10 font-mono leading-none tabular-nums tracking-[-0.05em] text-white drop-shadow-[0_0_25px_rgba(255,105,180,0.3)] relative z-10">
            {formatTime(timeLeft)}
          </div>

          <div className="grid grid-cols-2 gap-4 relative z-10">
            <button
              onClick={toggleTimer}
              className={`py-5 rounded-2xl font-black text-xl transition-all duration-300 shadow-lg active:scale-95 cursor-pointer ${isActive
                  ? 'bg-rose-500 hover:bg-rose-600 text-white shadow-rose-500/20'
                  : 'bg-brand-pink hover:bg-brand-pink-hover text-white shadow-brand-pink/20'
                }`}
            >
              {isActive ? 'Pause' : 'Start'}
            </button>

            <button
              onClick={resetTimer}
              className="py-5 rounded-2xl font-bold bg-slate-700/50 hover:bg-slate-700 text-slate-300 transition-all duration-300 active:scale-95 border border-slate-600/30 cursor-pointer"
            >
              Reset
            </button>
          </div>
        </div>

        {/* Weekly Stats Visualization */}
        <div className="bg-slate-800/30 backdrop-blur-lg rounded-[2rem] p-8 border border-slate-700/30 shadow-xl">
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-xs font-bold uppercase tracking-widest text-slate-400">Weekly Achievement</h2>
            <div className="flex gap-1">
              <div className="w-2 h-2 rounded-full bg-brand-pink"></div>
              <div className="w-2 h-2 rounded-full bg-brand-pink/40"></div>
              <div className="w-2 h-2 rounded-full bg-brand-pink/10"></div>
            </div>
          </div>

          <div className="flex items-end justify-between h-32 gap-2">
            {['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].map((day) => {
              const count = weeklyStats[day] || 0;
              const height = (count / maxSessions) * 100;
              const isToday = DAYS[new Date().getDay()] === day;

              return (
                <div key={day} className="flex-1 flex flex-col items-center gap-2 group">
                  <div className="relative w-full flex items-end justify-center h-full bg-slate-700/20 rounded-lg overflow-hidden">
                    {/* Bar */}
                    <div
                      className={`w-full rounded-t-sm transition-all duration-700 ease-out ${isToday ? 'bg-brand-pink shadow-[0_0_15px_rgba(255,105,180,0.5)]' : 'bg-slate-600 group-hover:bg-brand-pink/40'
                        }`}
                      style={{ height: `${Math.max(height, 5)}%` }}
                    ></div>
                    {/* Tooltip */}
                    <div className="absolute -top-7 left-1/2 -translate-x-1/2 bg-slate-700 text-[10px] py-0.5 px-1.5 rounded opacity-0 group-hover:opacity-100 transition-opacity whitespace-nowrap">
                      {count} focus
                    </div>
                  </div>
                  <span className={`text-[10px] font-bold uppercase ${isToday ? 'text-brand-pink' : 'text-slate-500'}`}>
                    {day}
                  </span>
                </div>
              );
            })}
          </div>
        </div>
      </div>

      <footer className="mt-12 text-center relative z-10">
        <p className="text-slate-500 text-sm font-medium tracking-wide">
          "오늘의 성취가 대표님의 내일을 만듭니다! 🫡"
        </p>
      </footer>
    </div>
  )
}

export default App
