import type {Ticket, TicketStatus} from '../../../types/ticket';

interface TicketTableProps {
    tickets: Ticket[];
    onStatusChange: (ticketId: number, status: TicketStatus) => void;
}

const statusStyles: Record<TicketStatus, string> = {
    OPEN: 'bg-blue-100 text-blue-700',
    IN_PROGRESS: 'bg-amber-100 text-amber-700',
    RESOLVED: 'bg-green-100 text-green-700',
    CLOSED: 'bg-slate-200 text-slate-700',
};

const allowedTransitions: Record<TicketStatus, TicketStatus[]> = {
    OPEN: ['IN_PROGRESS'],
    IN_PROGRESS: ['RESOLVED'],
    RESOLVED: ['CLOSED'],
    CLOSED: [],
};

function StatusDropdown({
                            ticket,
                            onStatusChange,
                        }: {
    ticket: Ticket;
    onStatusChange: (ticketId: number, status: TicketStatus) => void;
}) {
    const nextStatuses = allowedTransitions[ticket.status];

    if (nextStatuses.length === 0) {
        return (
            <span
                className={`inline-flex rounded-full px-3 py-1 text-xs font-medium ${statusStyles[ticket.status]}`}
            >
                {ticket.status}
            </span>
        );
    }

    return (
        <select
            aria-label={`Change status for ticket ${ticket.id}`}
            value={ticket.status}
            onChange={(event) =>
                onStatusChange(ticket.id, event.target.value as TicketStatus)
            }
            className={`cursor-pointer rounded-full px-3 py-1 text-xs font-medium ${statusStyles[ticket.status]}`}
        >
            <option value={ticket.status}>
                {ticket.status.replaceAll('_', ' ')}
            </option>

            {nextStatuses.map((status) => (
                <option key={status} value={status}>
                    {status.replaceAll('_', ' ')}
                </option>
            ))}
        </select>
    );
}

export default function TicketTable({tickets, onStatusChange}: TicketTableProps) {
    return (
        <>
            {/* Mobile and tablet ticket cards */}
            <div className="grid min-w-0 grid-cols-1 gap-3 sm:grid-cols-2 xl:hidden">
                {tickets.map((ticket) => (
                    <article
                        key={ticket.id}
                        className="min-w-0 rounded-xl border border-slate-200 bg-white p-4"
                    >
                        <div className="flex flex-wrap items-center justify-between gap-2">
                            <h4 className="font-semibold text-slate-900">
                                Ticket #{ticket.id}
                            </h4>

                            <StatusDropdown
                                ticket={ticket}
                                onStatusChange={onStatusChange}
                            />
                        </div>

                        <p className="mt-2 text-xs text-slate-500">
                            Customer ID: {ticket.customer_id}
                        </p>

                        <div className="mt-4 border-t border-slate-100 pt-3">
                            <p className="mb-1 text-xs font-medium text-slate-500">
                                Description
                            </p>

                            <p className="whitespace-pre-wrap text-sm leading-relaxed wrap-anywhere text-slate-700">
                                {ticket.description}
                            </p>
                        </div>
                    </article>
                ))}
            </div>

            {/* Desktop ticket table */}
            <div className="hidden min-w-0 overflow-x-auto xl:block">
                <table className="w-full table-fixed text-left text-sm">
                    <thead className="border-b border-slate-200 bg-slate-50 text-slate-500">
                    <tr>
                        <th scope="col" className="w-24 p-4">
                            Ticket ID
                        </th>

                        <th scope="col" className="w-32 p-4">
                            Customer ID
                        </th>

                        <th scope="col" className="p-4">
                            Description
                        </th>

                        <th scope="col" className="w-40 p-4">
                            Status
                        </th>
                    </tr>
                    </thead>

                    <tbody>
                    {tickets.map((ticket) => (
                        <tr
                            key={ticket.id}
                            className="border-b border-slate-100 hover:bg-slate-50"
                        >
                            <td className="p-4 font-medium text-slate-900">
                                #{ticket.id}
                            </td>

                            <td className="p-4 text-slate-700">
                                {ticket.customer_id}
                            </td>

                            <td className="whitespace-pre-wrap p-4 wrap-anywhere text-slate-700">
                                {ticket.description}
                            </td>

                            <td className="p-4">
                                <StatusDropdown
                                    ticket={ticket}
                                    onStatusChange={onStatusChange}
                                />
                            </td>
                        </tr>
                    ))}
                    </tbody>
                </table>
            </div>
        </>
    );
}