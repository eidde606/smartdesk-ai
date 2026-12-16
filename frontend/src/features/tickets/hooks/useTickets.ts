import {useQuery} from "@tanstack/react-query";
import {getTickets} from "../ticketApi.ts";
import type {TicketFilters} from "../../../types/ticket.ts";

export function useTickets(filters: TicketFilters = {}) {
    return useQuery({
        queryKey: ['tickets', filters],
        queryFn: () => getTickets(filters),
    })
}

