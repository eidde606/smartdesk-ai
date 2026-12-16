import { useState } from 'react';
import type { FormEvent } from 'react';
import { useCreateTicket } from '../hooks/useCreateTicket.ts';

interface ValidationError {
    field: 'customerId' | 'description';
    message: string;
}

const MAX_LENGTH = 500;

export default function CreateTicketForm() {
    const [customerId, setCustomerId] = useState('');
    const [description, setDescription] = useState('');
    const [validationErrors, setValidationErrors] =
        useState<ValidationError[]>([]);

    const createTicketMutation = useCreateTicket();

    function resetForm() {
        setCustomerId('');
        setDescription('');
        setValidationErrors([]);
    }

    function handleCancel() {
        resetForm();
        createTicketMutation.reset();
    }

    function handleSubmit(event: FormEvent<HTMLFormElement>) {
        event.preventDefault();

        if (createTicketMutation.isPending) {
            return;
        }

        createTicketMutation.reset();

        const parsedCustomerId = Number(customerId);
        const trimmedDescription = description.trim();
        const errors: ValidationError[] = [];

        if (!Number.isSafeInteger(parsedCustomerId) || parsedCustomerId <= 0) {
            errors.push({
                field: 'customerId',
                message: 'Please enter a valid customer ID.'
            });
        }

        if (!trimmedDescription) {
            errors.push({
                field: 'description',
                message: 'Please enter a description.'
            });
        } else if (description.length > MAX_LENGTH) {
            errors.push({
                field: 'description',
                message: `Description cannot exceed ${MAX_LENGTH} characters.`
            });
        }

        setValidationErrors(errors);

        if (errors.length > 0) {
            return;
        }

        createTicketMutation.mutate(
            {
                customer_id: parsedCustomerId,
                description: trimmedDescription
            },
            {
                onSuccess: () => {
                    resetForm();
                }
            }
        );
    }

    function clearFieldError(field: ValidationError['field']) {
        setValidationErrors((previous) =>
            previous.filter((error) => error.field !== field)
        );

        if (createTicketMutation.isError || createTicketMutation.isSuccess) {
            createTicketMutation.reset();
        }
    }

    const customerIdError = validationErrors.find(
        (error) => error.field === 'customerId'
    )?.message;

    const descriptionError = validationErrors.find(
        (error) => error.field === 'description'
    )?.message;

    return (
        <div className="min-w-0 rounded-xl border border-slate-200 bg-white p-4 shadow-sm sm:p-6">

            <h2 className="text-lg font-semibold text-slate-900 sm:text-xl">
                Create New Ticket
            </h2>

            <p className="mt-1 text-sm text-slate-500">
                Submit a new customer support request.
            </p>

            <form
                className="mt-5 space-y-5 sm:mt-6"
                onSubmit={handleSubmit}
                noValidate
            >
                {/* Customer ID */}
                <div className="min-w-0">
                    <label
                        htmlFor="customerId"
                        className="mb-2 block text-sm font-medium text-slate-700"
                    >
                        Customer ID *
                    </label>

                    <input
                        id="customerId"
                        type="number"
                        inputMode="numeric"
                        min={1}
                        step={1}
                        required
                        placeholder="Enter customer ID"
                        value={customerId}
                        disabled={createTicketMutation.isPending}
                        aria-invalid={Boolean(customerIdError)}
                        aria-describedby={
                            customerIdError
                                ? 'customerId-error'
                                : undefined
                        }
                        onChange={(event) => {
                            setCustomerId(event.target.value);
                            clearFieldError('customerId');
                        }}
                        className={`min-h-11 w-full min-w-0 rounded-lg border px-4 py-2 text-base outline-none focus:ring-2 disabled:bg-slate-100 sm:text-sm ${
                            customerIdError
                                ? 'border-red-500 focus:border-red-500 focus:ring-red-100'
                                : 'border-slate-300 focus:border-indigo-500 focus:ring-indigo-100'
                        }`}
                    />

                    {customerIdError && (
                        <p
                            id="customerId-error"
                            role="alert"
                            className="mt-1 text-xs text-red-600"
                        >
                            {customerIdError}
                        </p>
                    )}
                </div>

                {/* Description */}
                <div className="min-w-0">
                    <label
                        htmlFor="description"
                        className="mb-2 block text-sm font-medium text-slate-700"
                    >
                        Description *
                    </label>

                    <textarea
                        id="description"
                        rows={4}
                        required
                        maxLength={MAX_LENGTH}
                        placeholder="Describe the customer's issue..."
                        value={description}
                        disabled={createTicketMutation.isPending}
                        aria-invalid={Boolean(descriptionError)}
                        aria-describedby={
                            descriptionError
                                ? 'description-error description-count'
                                : 'description-count'
                        }
                        onChange={(event) => {
                            setDescription(event.target.value);
                            clearFieldError('description');
                        }}
                        className={`min-h-28 w-full min-w-0 resize-y rounded-lg border px-4 py-3 text-base outline-none focus:ring-2 disabled:bg-slate-100 sm:text-sm ${
                            descriptionError
                                ? 'border-red-500 focus:border-red-500 focus:ring-red-100'
                                : 'border-slate-300 focus:border-indigo-500 focus:ring-indigo-100'
                        }`}
                    />

                    <div className="mt-1 flex flex-wrap items-start justify-between gap-2">

                        {descriptionError && (
                            <p
                                id="description-error"
                                role="alert"
                                className="min-w-0 text-xs text-red-600"
                            >
                                {descriptionError}
                            </p>
                        )}

                        <p
                            id="description-count"
                            className="ml-auto shrink-0 text-xs text-slate-500"
                        >
                            {description.length} / {MAX_LENGTH} characters
                        </p>
                    </div>
                </div>

                {/* API error */}
                {createTicketMutation.isError && (
                    <div
                        role="alert"
                        className="rounded-lg border border-red-200 bg-red-50 p-3 text-sm wrap-anywhere text-red-700"
                    >
                        Unable to confirm ticket creation. Check the ticket
                        list before trying again.
                    </div>
                )}

                {/* Success notification */}
                {createTicketMutation.isSuccess && (
                    <div
                        role="status"
                        className="rounded-lg border border-green-200 bg-green-50 p-3 text-sm wrap-anywhere text-green-700"
                    >
                        Ticket #{createTicketMutation.data.id} created successfully.
                    </div>
                )}

                {/* Responsive action buttons */}
                <div className="flex flex-col gap-3 border-t border-slate-200 pt-4 sm:flex-row sm:justify-end">

                    <button
                        type="button"
                        onClick={handleCancel}
                        disabled={createTicketMutation.isPending}
                        className="min-h-11 w-full cursor-pointer rounded-lg border border-slate-300 px-4 py-2 text-sm font-medium text-slate-700 transition-colors hover:bg-slate-100 disabled:cursor-not-allowed disabled:opacity-50 sm:w-auto"
                    >
                        Cancel
                    </button>

                    <button
                        type="submit"
                        disabled={createTicketMutation.isPending}
                        className="min-h-11 w-full cursor-pointer rounded-lg bg-indigo-600 px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-50 sm:w-auto"
                    >
                        {createTicketMutation.isPending
                            ? 'Creating...'
                            : 'Create Ticket'}
                    </button>

                </div>
            </form>
        </div>
    );
}