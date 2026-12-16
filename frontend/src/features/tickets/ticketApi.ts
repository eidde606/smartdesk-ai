import {apiClient} from "../../api/client.ts";
import type {Ticket, TicketCreate, TicketFilters, TicketStatus} from "../../types/ticket.ts";


export async function getTickets(ticketFilters: TicketFilters = {}): Promise<Ticket[]> {
    const response = await apiClient.get<Ticket[]>('/tickets', {
        params: ticketFilters
    })
    return response.data;

}

export async function createTicket(ticketCreate: TicketCreate): Promise<Ticket> {
    const response = await apiClient.post<Ticket>('/tickets', ticketCreate)
    return response.data;
}

export async function updateTicket(ticketId: number, status: TicketStatus): Promise<Ticket> {
    const response = await apiClient.patch<Ticket>(`/tickets/${ticketId}/status`, {
        status
    });
    return response.data;

}
