import {useState} from 'react';
import {useTickets} from '../features/tickets/hooks/useTickets.ts';
import TicketTable from '../features/tickets/components/TicketTable.tsx';
import CreateTicketForm from '../features/tickets/components/CreateTicketForm.tsx';
import type {TicketStatus} from '../types/ticket';
import {useUpdateTicket} from '../features/tickets/hooks/useUpdateTicket.ts';

const filterStyles =
    'min-h-11 w-full min-w-0 rounded-lg border border-slate-300 bg-white px-3 py-2 text-base text-slate-700 outline-none focus:border-indigo-500 focus:ring-2 focus:ring-indigo-100 sm:text-sm';

const paginationStyles =
    'min-h-11 cursor-pointer rounded-lg border border-slate-300 px-3 py-2 text-sm font-medium hover:bg-slate-100 disabled:cursor-not-allowed disabled:opacity-40 sm:px-4';

export default function TicketsPage() {
    const [status, setStatus] = useState<TicketStatus | ''>('');
    const [customerId, setCustomerId] = useState('');
    const [limit, setLimit] = useState(10);
    const [offset, setOffset] = useState(0);
    const updateTicketMutation = useUpdateTicket();

    const {data, isLoading, isError} = useTickets({
        status: status || undefined,
        customer_id: customerId ? Number(customerId) : undefined,
        limit,
        offset,
    });

    function resetFilters() {
        setStatus('');
        setCustomerId('');
        setOffset(0);
    }

    function handleStatusChange(ticketId: number, status: TicketStatus) {
        updateTicketMutation.mutate({
            ticketId,
            status
        })
    }

    return (
        <section className="min-w-0 space-y-5 sm:space-y-8">

            <div>
                <h2 className="text-2xl font-bold text-slate-900 sm:text-3xl">
                    Support Tickets
                </h2>

                <p className="mt-2 text-sm text-slate-500 sm:text-base">
                    Manage and prioritize customer support requests.
                </p>
            </div>

            <CreateTicketForm/>

            <div className="min-w-0 rounded-xl border border-slate-200 bg-white p-4 shadow-sm sm:p-6">

                <h3 className="text-lg font-semibold text-slate-900">
                    All Tickets
                </h3>

                {/* Responsive filters */}
                <div className="my-5 grid grid-cols-1 items-end gap-3 sm:grid-cols-2 xl:grid-cols-4">

                    <div className="min-w-0">
                        <label
                            htmlFor="status-filter"
                            className="mb-2 block text-sm font-medium"
                        >
                            Status
                        </label>

                        <select
                            id="status-filter"
                            value={status}
                            onChange={(event) => {
                                setStatus(event.target.value as TicketStatus | '');
                                setOffset(0);
                            }}
                            className={filterStyles}
                        >
                            <option value="">All statuses</option>
                            <option value="OPEN">Open</option>
                            <option value="IN_PROGRESS">In Progress</option>
                            <option value="RESOLVED">Resolved</option>
                            <option value="CLOSED">Closed</option>
                        </select>
                    </div>

                    <div className="min-w-0">
                        <label
                            htmlFor="customer-filter"
                            className="mb-2 block text-sm font-medium"
                        >
                            Customer ID
                        </label>

                        <input
                            id="customer-filter"
                            type="number"
                            inputMode="numeric"
                            min={1}
                            value={customerId}
                            placeholder="All customers"
                            onChange={(event) => {
                                const value = event.target.value;

                                if (
                                    value === '' ||
                                    (
                                        Number.isSafeInteger(Number(value)) &&
                                        Number(value) > 0
                                    )
                                ) {
                                    setCustomerId(value);
                                    setOffset(0);
                                }
                            }}
                            className={filterStyles}
                        />
                    </div>

                    <div className="min-w-0">
                        <label
                            htmlFor="page-size"
                            className="mb-2 block text-sm font-medium"
                        >
                            Rows per page
                        </label>

                        <select
                            id="page-size"
                            className={filterStyles}
                            value={limit}
                            onChange={(event) => {
                                setLimit(Number(event.target.value));
                                setOffset(0);
                            }}
                        >
                            <option value={2}>2</option>
                            <option value={5}>5</option>
                            <option value={10}>10</option>
                            <option value={20}>20</option>
                        </select>
                    </div>

                    <button
                        type="button"
                        onClick={resetFilters}
                        className="min-h-11 w-full cursor-pointer rounded-lg border border-slate-300 bg-white px-4 py-2 text-sm font-medium text-slate-700 hover:bg-slate-100"
                    >
                        Reset filters
                    </button>
                </div>

                {/* Query states */}
                {isLoading && (
                    <p role="status" className="py-6 text-center text-sm text-slate-500">
                        Loading tickets...
                    </p>
                )}

                {isError && (
                    <p role="alert" className="py-6 text-center text-sm text-red-600">
                        Unable to load tickets.
                    </p>
                )}

                {!isLoading && !isError && data?.length === 0 && (
                    <p className="py-6 text-center text-sm text-slate-500">
                        No tickets found.
                    </p>
                )}

                {!isLoading && !isError && data && data.length > 0 && (
                    <TicketTable
                        tickets={data}
                        onStatusChange={handleStatusChange}
                    />
                )}

                {/* Responsive pagination */}
                <div className="mt-5 flex flex-wrap items-center justify-between gap-2 border-t border-slate-100 pt-4">

                    <button
                        type="button"
                        className={paginationStyles}
                        onClick={() => setOffset((previous) =>
                            Math.max(0, previous - limit)
                        )}
                        disabled={offset === 0}
                    >
                        Previous
                    </button>

                    <span className="text-sm font-medium text-slate-600">
                        Page {offset / limit + 1}
                    </span>

                    <button
                        type="button"
                        className={paginationStyles}
                        onClick={() => setOffset((previous) => previous + limit)}
                        disabled={
                            isLoading ||
                            isError ||
                            (data?.length ?? 0) < limit
                        }
                    >
                        Next
                    </button>

                </div>
            </div>
        </section>
    );
}