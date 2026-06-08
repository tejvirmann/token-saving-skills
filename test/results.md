# Caveman Skill — Test Results (OpenCode)

Runner: `opencode run`  |  Metric: word count

## Word Counts

| # | Prompt | Normal | Caveman | Saved | % |
|---|--------|--------|---------|-------|---|
| 1 | Explain what a React hook is and when you'd use useStat... | 283 | 120 | 163 | 58% |
| 2 | Why would a Python async function return a coroutine ob... | 266 | 76 | 190 | 71% |
| **Total** | | **549** | **196** | **353** | **64%** |

## Response Comparisons

### 1. Explain what a React hook is and when you'd use useState vs useReducer.

**Normal** (283 words):

## React Hooks
Hooks are functions that let you "hook into" React state and lifecycle features from function components. They were introduced in React 16.8 to replace class components for managing state and side effects.
---
## `useState`
```js
const [count, setCount] = useState(0);
```
**Use when:**
- State is a **single, simple value** (number, string, boolean, array)
- State updates are **independent** of each other
- Next state does **not depend on complex logic** from the previous state
**Example:**
```js
const [isOpen, setIsOpen] = useState(false);
const [username, setUsername] = useState('');
```
---
## `useReducer`
```js
const [state, dispatch] = useReducer(reducer, initialState);
```
**Use when:**
- State is a **complex object** with multiple sub-values
- Next state **depends on previous state** in non-trivial ways
- You have **multiple related state transitions** (like a state machine)
- You want to **co-locate update logic** in one place (the reducer)
**Example:**
```js
const initialState = { count: 0, loading: false, error: null };
function reducer(state, action) {
  switch (action.type) {
    case 'increment': return { ...state, count: state.count + 1 };
    case 'setLoading': return { ...state, loading: action.payload };
    case 'setError':   return { ...state, error: action.payload };
    default: throw new Error('Unknown action');
  }
}
const [state, dispatch] = useReducer(reducer, initialState);
dispatch({ type: 'increment' });
```
---
## Decision Rule
| Scenario | Use |
|---|---|
| Toggle a boolean | `useState` |
| Track a form field | `useState` |
| Manage form with validation + submission state | `useReducer` |
| Fetch data (loading/error/data) | `useReducer` |
| State updates trigger other state updates | `useReducer` |
A common guideline: if you find yourself writing **3+ related `useState` calls** that change together, consolidate them into `useReducer`.

**Caveman** (120 words):

**React hook** = function letting you use React state/lifecycle in function components.
**useState** — simple, independent value.
```js
const [count, setCount] = useState(0);
```
Use when: one or two unrelated pieces of state, next value doesn't depend on complex logic.
**useReducer** — state machine pattern.
```js
const [state, dispatch] = useReducer(reducer, initialState);
```
Use when:
- next state depends on previous state + action type
- multiple sub-values in one state object
- update logic complex enough to extract/test separately
- multiple actions share state (e.g., form with `SET_FIELD`, `RESET`, `SUBMIT`)
**Rule of thumb:** `useState` default. Reach for `useReducer` when you find yourself writing multiple `useState` setters in the same event handler, or state transitions feel like a state machine.

### 2. Why would a Python async function return a coroutine object instead of the actual result?

**Normal** (266 words):

When you call an `async def` function **without** `await`, Python doesn't execute it — it returns a **coroutine object** (a suspended computation waiting to be run).
## The core issue
```python
async def fetch_data():
    return 42
result = fetch_data()   # Returns <coroutine object fetch_data at 0x...>
print(result)           # <coroutine object ...>  ← NOT 42
```
You must `await` it:
```python
result = await fetch_data()  # Returns 42
print(result)                # 42
```
## Common causes
**1. Forgot to `await`**
```python
# Wrong
data = some_async_func()
# Right
data = await some_async_func()
```
**2. Called from a non-async context**
```python
# Wrong — can't use await here
def main():
    result = fetch_data()  # coroutine, not result
# Right — use asyncio.run() at the entry point
import asyncio
def main():
    result = asyncio.run(fetch_data())
```
**3. Stored the call before awaiting**
```python
# Wrong
coro = fetch_data()
do_something_with(coro)  # passing a coroutine, not the value
# Right
value = await fetch_data()
do_something_with(value)
```
**4. Missing `await` in a chain**
```python
async def process():
    data = fetch_data()        # forgot await — data is a coroutine
    return data.some_field     # AttributeError or wrong type
```
## How to spot it
- You'll see `<coroutine object ...>` in print output or reprs
- Python will emit a **`RuntimeWarning: coroutine 'X' was never awaited`** if the coroutine is garbage-collected without being run
- Type checkers (mypy, pyright) will flag this as a type mismatch
## Key mental model
`async def` creates a **factory** for coroutines. Calling it just builds the coroutine — it does no work. Only `await` (or `asyncio.run` / `loop.run_until_complete`) actually executes it.

**Caveman** (76 words):

Caveman mode on.
`async def` returns coroutine object when called. Need `await` to run it.
**Cause:** forgot `await`
```python
result = my_async_func()   # coroutine object
result = await my_async_func()  # actual result
```
**Other causes:**
- Running outside event loop — use `asyncio.run(my_async_func())`
- Calling from sync context — can't `await` there, need `asyncio.run()`
- Nested `asyncio.run()` — fails if loop already running; use `await` instead
**Quick check:** `RuntimeWarning: coroutine was never awaited` = missing `await`.
