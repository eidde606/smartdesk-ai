import { useMutation, useQueryClient } from '@tanstack/react-query';
import { updateTicket } from '../ticketApi.ts';
import type { TicketStatus } from '../../../types/ticket.ts';

export function useUpdateTicket() {
    const queryClient = useQueryClient();

    return useMutation({
        mutationFn: ({ ticketId, status }: {
            ticketId: number;
            status: TicketStatus;
        }) => updateTicket(ticketId, status),

        onSuccess: () => {
            return queryClient.invalidateQueries({
                queryKey: ['tickets']
            });
        },
    });
}