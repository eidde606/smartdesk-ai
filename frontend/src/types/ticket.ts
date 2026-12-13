export type TicketStatus =
    | 'OPEN'
    | 'IN_PROGRESS'
    | 'RESOLVED'
    | 'CLOSED'

export interface Ticket {
    id: number
    customer_id: number
    description: string
    status: TicketStatus
}


export interface TicketFilters {
    status?: TicketStatus
    customer_id?: number
    limit?: number
    offset?: number
}

export interface TicketCreate{
    customer_id: number
    description: string
}