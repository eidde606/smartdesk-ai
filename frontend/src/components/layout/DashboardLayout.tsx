import { useRef } from 'react';
import type { ReactNode } from 'react';
import {
    LayoutDashboard,
    Ticket,
    Bot,
    BookOpen,
    ChartNoAxesCombined,
    Settings,
    Menu,
    X,
} from 'lucide-react';

const navigation = [
    { name: 'Overview', icon: LayoutDashboard },
    { name: 'Tickets', icon: Ticket },
    { name: 'AI Assistant', icon: Bot },
    { name: 'Knowledge Base', icon: BookOpen },
    { name: 'Analytics', icon: ChartNoAxesCombined },
    { name: 'Settings', icon: Settings },
];

interface DashboardLayoutProps {
    children: ReactNode;
}

function SidebarNavigation() {
    return (
        <nav aria-label="Main navigation" className="space-y-2">
            {navigation.map(({ name, icon: Icon }) => (
                <div
                    key={name}
                    aria-current={name === 'Tickets' ? 'page' : undefined}
                    className={`flex min-h-11 items-center gap-3 rounded-lg p-3 ${
                        name === 'Tickets'
                            ? 'bg-indigo-600 text-white'
                            : 'text-slate-400'
                    }`}
                >
                    <Icon size={20} className="shrink-0" aria-hidden="true" />
                    <span>{name}</span>
                </div>
            ))}
        </nav>
    );
}

export default function DashboardLayout({
    children,
}: DashboardLayoutProps) {
    const drawerRef = useRef<HTMLDialogElement>(null);

    return (
        <div className="flex min-h-dvh bg-slate-100">

            {/* Desktop sidebar */}
            <aside className="sticky top-0 hidden h-dvh w-64 shrink-0 overflow-y-auto bg-slate-900 p-5 text-white lg:block">
                <div className="mb-10 flex items-center gap-3">
                    <Bot className="shrink-0 text-indigo-400" size={30} />
                    <h1 className="text-xl font-bold">SmartDesk AI</h1>
                </div>

                <SidebarNavigation />
            </aside>

            {/* Mobile navigation drawer */}
            <dialog
                ref={drawerRef}
                aria-label="Navigation menu"
                onClick={(event) => {
                    if (event.target === event.currentTarget) {
                        drawerRef.current?.close();
                    }
                }}
                className="fixed inset-y-0 left-0 m-0 h-dvh max-h-none w-72 max-w-[85vw] border-0 bg-slate-900 p-0 text-white backdrop:bg-slate-950/60"
            >
                <div className="min-h-full p-5">
                    <div className="mb-8 flex items-center justify-between gap-3">
                        <div className="flex items-center gap-3">
                            <Bot className="text-indigo-400" size={28} />
                            <span className="text-lg font-bold">
                                SmartDesk AI
                            </span>
                        </div>

                        <button
                            type="button"
                            aria-label="Close navigation"
                            onClick={() => drawerRef.current?.close()}
                            className="flex size-11 shrink-0 items-center justify-center rounded-lg text-slate-300 hover:bg-slate-800"
                        >
                            <X size={22} />
                        </button>
                    </div>

                    <SidebarNavigation />
                </div>
            </dialog>

            {/* Main content */}
            <main className="min-w-0 flex-1">
                <header className="sticky top-0 z-20 flex min-h-16 items-center gap-3 border-b border-slate-200 bg-white px-4 py-3 sm:px-6 lg:px-8">

                    <button
                        type="button"
                        aria-label="Open navigation"
                        aria-haspopup="dialog"
                        onClick={() => drawerRef.current?.showModal()}
                        className="flex size-11 shrink-0 items-center justify-center rounded-lg text-slate-700 hover:bg-slate-100 lg:hidden"
                    >
                        <Menu size={24} />
                    </button>

                    <div className="min-w-0">
                        <p className="font-bold text-slate-900 lg:hidden">
                            SmartDesk AI
                        </p>

                        <p className="text-xs text-slate-500 sm:text-sm">
                            Workspace / Tickets
                        </p>
                    </div>
                </header>

                <div className="mx-auto w-full max-w-screen-2xl p-3 sm:p-6 lg:p-8">
                    {children}
                </div>
            </main>
        </div>
    );
}