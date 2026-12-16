import { useMutation, useQueryClient } from '@tanstack/react-query';
import { createTicket } from '../ticketApi.ts';

export function useCreateTicket() {
    const queryClient = useQueryClient();

    return useMutation({
        mutationFn: createTicket,
        onSuccess: () => {
            return queryClient.invalidateQueries({
                queryKey: ['tickets'],
            });
        }
    });
}