import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { cleanup, fireEvent, render, screen } from '@testing-library/react'
import App from './App'

const summary = {
  currencies: [{
    currency: 'USD', balance: '2150.00', income: '2500.00', expenses: '350.00',
    savings_rate: 86, monthly: [],
    categories: [{ category: 'Food', amount: '350.00' }],
  }],
  unresolved_transactions: 0,
}
const transactions = [
  { id: 1, title: 'Groceries', amount: '350.00', currency: 'USD', type: 'expense', category: 'Food', date: '2026-11-02' },
]
const budgets = [{ id: 1, category: 'Food', limit: '500.00', spent: '350.00', currency: 'USD' }]
const goals = [{ id: 1, name: 'Emergency fund', target_amount: '1000.00', saved_amount: '250.00', currency: 'USD' }]

function mockApi({ online = true } = {}) {
  const requests = []
  vi.stubGlobal('fetch', vi.fn(async (url, options = {}) => {
    requests.push({ url, options })
    if (!online && url !== '/api/auth/login' && url !== '/api/auth/register') throw new Error('Network unavailable')
    if (url.endsWith('/currencies')) return { ok: true, json: async () => [{ code: 'USD', exponent: 2 }, { code: 'JPY', exponent: 0 }] }
    if (url === '/api/auth/login' || url === '/api/auth/register') return { ok: true, json: async () => ({ access_token: 'test-token', token_type: 'bearer', user: { id: 1, email: 'tester@example.com' } }) }
    const data = {
      '/api/summary': summary,
      '/api/transactions': transactions,
      '/api/budgets': budgets,
      '/api/goals': goals,
      
    }
    return { ok: true, json: async () => data[url] ?? {} }
  }))
  return requests
}

async function renderAuthenticatedApp({ selectCurrency = true } = {}) {
  render(<App />)
  fireEvent.change(screen.getByLabelText('Email address'), { target: { value: 'tester@example.com' } })
  fireEvent.change(screen.getByLabelText('Password'), { target: { value: 'securepass123' } })
  fireEvent.click(screen.getByRole('button', { name: 'Sign in' }))
  expect(await screen.findByText('Good to see you.')).toBeInTheDocument()
  if (selectCurrency) {
    await screen.findByRole('option', { name: 'USD' })
    fireEvent.change(screen.getByLabelText('Display and entry currency'), { target: { value: 'USD' } })
  }
}

describe('FinTrack application', () => {
  beforeEach(() => mockApi())
  afterEach(() => {
    cleanup()
    vi.unstubAllGlobals()
  })

  it('loads dashboard metrics and recent transactions in the selected currency', async () => {
    await renderAuthenticatedApp()
    expect(await screen.findByText('Groceries')).toBeInTheDocument()
    expect(screen.getByText('$2,150.00')).toBeInTheDocument()
    expect(screen.getByText('$2,500.00')).toBeInTheDocument()
    expect(screen.getByText('86%')).toBeInTheDocument()
  })

  it('filters transactions using the accessible search field', async () => {
    await renderAuthenticatedApp()
    await screen.findByText('Groceries')
    fireEvent.change(screen.getByRole('textbox', { name: 'Search transactions' }), { target: { value: 'not found' } })
    fireEvent.click(screen.getByText('View all →'))
    expect(screen.getByText('No matching transactions found.')).toBeInTheDocument()
  })

  it('opens the transaction form from the primary action', async () => {
    await renderAuthenticatedApp()
    await screen.findByText('Groceries')
    fireEvent.click(screen.getByRole('button', { name: 'Add transaction' }))
    expect(screen.getByText('New transaction')).toBeInTheDocument()
    expect(screen.getByPlaceholderText('e.g. Grocery shopping')).toBeInTheDocument()
    expect(screen.getByRole('button', { name: 'Close transaction dialog' })).toBeInTheDocument()
  })

  it('shows budget usage with an accessible progress indicator', async () => {
    await renderAuthenticatedApp()
    fireEvent.click(screen.getByRole('button', { name: 'Budgets' }))
    expect(await screen.findByRole('heading', { name: 'Food' })).toBeInTheDocument()
    expect(screen.getAllByRole('progressbar', { name: 'Food budget usage' })).toHaveLength(2)
    expect(screen.getAllByRole('progressbar', { name: 'Food budget usage' })[0]).toHaveAttribute('aria-valuenow', '70')
    fireEvent.click(screen.getByRole('button', { name: 'Create budget' }))
    expect(screen.getByText('Create monthly budget')).toBeInTheDocument()
  })

  it('opens savings goals and the contribution dialog', async () => {
    await renderAuthenticatedApp()
    fireEvent.click(screen.getByRole('button', { name: 'Savings goals' }))
    expect(await screen.findByText('Emergency fund')).toBeInTheDocument()
    expect(screen.getByRole('progressbar', { name: 'Emergency fund savings progress' })).toHaveAttribute('aria-valuenow', '25')
    fireEvent.click(screen.getByRole('button', { name: 'Add funds to Emergency fund' }))
    expect(screen.getByText('Add to Emergency fund')).toBeInTheDocument()
    expect(screen.getByRole('button', { name: 'Close contribution dialog' })).toBeInTheDocument()
  })

  it('shows a clear offline message when the API cannot be reached', async () => {
    mockApi({ online: false })
    await renderAuthenticatedApp({ selectCurrency: false })
    expect(await screen.findByText(/Backend is offline/)).toBeInTheDocument()
    expect(screen.getByText('Waiting for API')).toBeInTheDocument()
  })
})
