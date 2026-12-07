export type PersonType = 'PHYSICAL' | 'LEGAL';
export type TransferStatus = 'PENDING' | 'EXECUTED' | 'REJECTED' | 'CANCELED';
export type TransferType = 'NORMAL' | 'INSTANT';
export interface Beneficiary { id: string; lastName: string; firstName: string; rib: string; personType: PersonType }
export interface Transfer { id: string; beneficiaryId: string; sourceRib: string; amount: number; description: string; date: string; type: TransferType; status: TransferStatus }
export interface ChatAnswer { sessionId: string; answer: string; toolsUsed: string[] }

export const statusLabels: Record<TransferStatus, string> = { PENDING: 'En attente', EXECUTED: 'Exécuté', REJECTED: 'Rejeté', CANCELED: 'Annulé' };
export const sourceAccounts = [
  { rib: '011780000000000000000125', label: 'Compte courant', balance: 50000 },
  { rib: '011780000000000000000222', label: 'Compte secondaire', balance: 500 },
  { rib: '011780000000000000000319', label: 'Compte de test', balance: 100 },
];
export const money = (amount: number) => new Intl.NumberFormat('fr-MA', { minimumFractionDigits: 2, maximumFractionDigits: 2 }).format(amount);
export const fullName = (person?: Beneficiary) => person ? `${person.firstName} ${person.lastName}` : 'Bénéficiaire inconnu';
export const groupedRib = (rib: string) => rib.match(/.{1,4}/g)?.join(' ') ?? rib;

export async function api<T>(path: string, init: RequestInit = {}): Promise<T> {
  const response = await fetch(`/api${path}`, { ...init, headers: { ...(init.body ? { 'Content-Type': 'application/json' } : {}), ...init.headers }, signal: AbortSignal.timeout(90000) });
  if (!response.ok) {
    const problem = await response.json().catch(() => null);
    throw new Error(problem?.detail ?? `Le service a répondu avec le code ${response.status}. Réessayez dans un instant.`);
  }
  if (response.status === 204) return undefined as T;
  return response.json() as Promise<T>;
}

export async function waitProjection<T>(path: string, ready: (value: T) => boolean = () => true): Promise<boolean> {
  for (let attempt = 0; attempt < 20; attempt++) {
    try { if (ready(await api<T>(path))) return true; } catch { /* A 202 may precede the query projection. */ }
    await new Promise(resolve => setTimeout(resolve, 400));
  }
  return false;
}
