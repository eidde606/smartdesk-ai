export type TicketStatus =
    | 'OPEN'
    | 'IN_PROGRESS'
    | 'RESOLVED'
    | 'CLOSED'


export type TicketCategory =
    | 'TECHNICAL_SUPPORT'
    | 'BILLING'
    | 'ACCOUNT'
    | 'GENERAL_INQUIRY'
    | 'OTHER';

export type TicketPriority =
    | 'LOW'
    | 'MEDIUM'
    | 'HIGH'
    | 'CRITICAL';

export interface Ticket {
    id: number
    customer_id: number
    description: string
    status: TicketStatus
    category: TicketCategory | null;
    priority: TicketPriority | null;
    summary: string | null;
    requires_human_review: boolean;
}


export interface TicketFilters {
    status?: TicketStatus
    customer_id?: number
    limit?: number
    offset?: number
}

export interface TicketCreate {
    customer_id: number
    description: string
}

