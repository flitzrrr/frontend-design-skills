# Domain: Component Architecture

> Modern UI component patterns for agent-based applications. Derived from 21st.dev Agent SDK documentation, their template library, and award-winning products on Godly/Dribbble/Behance.

## Principles

1. **Composition over inheritance** -- Components are built by assembling small, specialized parts, not by extending large base classes. Props for configuration, children for content, slots for variation.
2. **Server-first, client where necessary** -- Server Components as the default. Client Components only for interactivity (state, event handlers, browser APIs). The 21st.dev SDK uses Next.js with this separation.
3. **Agent-ready design** -- Components must natively support streaming content, tool calls, and asynchronous state transitions. Chat UIs are not optional but a core pattern.
4. **Token-based theming** -- Design tokens (CSS custom properties) control all visual aspects. No hardcoding of colors, spacing, or font sizes in components.
5. **Accessibility as architecture** -- ARIA roles, keyboard navigation, and focus management are part of the component definition, not afterthoughts.
6. **Composable primitives** -- Base primitives (Button, Input, Text, Box) are unstyled and maximally flexible. Design system components build on top of them.

## Rules

### Component Structure

- **DO** define each component as a single file with a clear export. One component = one responsibility.
- **DO** explicitly type the props interface. TypeScript interfaces for all public props. Zod schemas for validated inputs (21st.dev pattern).
- **DO** use compound components for complex UI elements:
  ```
  <Card>
    <Card.Header />
    <Card.Body />
    <Card.Footer />
  </Card>
  ```
- **DO** use variants with class-variance-authority (cva) or similar libraries instead of conditional classes.
- **AVOID** components with more than 10 props. Too many props = too many responsibilities. Split them up.
- **AVOID** runtime CSS-in-JS. Use Tailwind CSS or CSS Modules for static styles. 21st.dev and Godly-featured products use Tailwind.
- **AVOID** div soup. Use semantic HTML elements (section, article, nav, header, footer, main).

### Chat UI Architecture

- **DO** build a three-panel chat architecture following the 21st.dev pattern:
  - **Thread Sidebar**: List of past conversations. Scrollable, with search functionality.
  - **Chat Panel**: Message stream with input field. Primary interaction area.
  - **Context Panel**: Optional, for results, previews, forms.
- **DO** differentiate message components by role:
  - **User Message**: Right-aligned, accent color, compact layout.
  - **Assistant Message**: Left-aligned, neutral, expandable for tool results.
  - **System Message**: Centered, subtle, informational.
  - **Tool Call**: Visually distinct with status indicator (executing/succeeded/failed).
- **DO** implement streaming rendering: display text character-by-character or word-by-word. Cursor indicator during generation. The 21st.dev SDK uses SSE streaming with the AI SDK.
- **DO** lazy-load message history. Only render the last N messages initially; load older messages on scroll up.
- **AVOID** keeping the entire message history in client state. Use server-side persistence; the client displays only the active view.
- **AVOID** blocking rendering during tool execution. Progress indicators show that the system is working.

### Agent Tool Visualization

- **DO** visually represent tool calls in the chat stream:
  - **Tool Name**: As a label/badge preceding the result.
  - **Input Parameters**: Collapsible, viewable for power users.
  - **Result**: Formatted per tool type (text, table, code, image).
  - **Status**: Loading spinner > success checkmark > error icon.
- **DO** render tool results as embedded cards within the message stream. Not as a separate view.
- **DO** make error states for tools explicit: what went wrong, what can the user do.
- **AVOID** tool calls without visual feedback. The user must know at all times what the system is doing.
- **AVOID** raw JSON output for tool results. Always formatted and human-readable.

### Sandbox UI Patterns

- **DO** visually communicate sandbox state (following the 21st.dev model):
  - **Created**: Visual indicator that the environment is ready.
  - **Active**: Green status dot or bar.
  - **Executing**: Animated state with progress indication.
  - **Terminated**: Final state with result summary.
- **DO** render file trees for sandbox contents as an interactive tree structure. Click opens a file preview.
- **AVOID** sandbox details in the default view. Progressive disclosure: details only on demand.

### Theming and Design Tokens

- **DO** implement a three-tier token system:
  - **Global Tokens**: Raw values (colors.blue.500, spacing.4, radius.md).
  - **Semantic Tokens**: Purpose-bound (color.primary, color.surface, spacing.section).
  - **Component Tokens**: Specific (button.bg, card.padding, input.border).
- **DO** handle theme switching via CSS custom properties with a data attribute or class on html/body.
- **DO** define tokens in a central file and import from there. No scattered magic numbers.
- **DO** support dark/light as a minimum, optionally: high contrast, brand-specific themes.
- **AVOID** inline styles for themable values. Always reference tokens.
- **AVOID** token names that describe colors (--blue-500). Use semantic names (--color-primary).

### Form Components

- **DO** build forms following the 21st.dev form autocomplete pattern:
  - **Tabbed Forms**: Multi-step forms with tab navigation.
  - **Schema-driven**: Zod schemas define fields and validation.
  - **Agent-fillable**: Forms can be populated by an agent via tool call.
- **DO** use React Hook Form or similar libraries for performance (uncontrolled components).
- **DO** maintain consistent field anatomy: Label > Input > Helper Text > Error Message.
- **AVOID** custom selects without keyboard support. Use native select or Radix UI Select.
- **AVOID** forms without loading and success states after submit.

### Responsive Components

- **DO** use container queries for component-based responsiveness. Not just viewport breakpoints.
- **DO** treat mobile variants as distinct states, not CSS overrides. Chat panel becomes fullscreen on mobile; sidebar becomes a drawer.
- **DO** ensure touch targets are at least 44x44px on mobile devices.
- **AVOID** horizontal scrolling within components on mobile (exception: explicit carousels).
- **AVOID** hover-dependent interactions without a touch alternative.

## Patterns

### Streaming Chat Message
**When:** Every AI-powered chat application.
**What:** Message rendered character-by-character during SSE stream. Blinking cursor at the end. Markdown rendering for formatted responses. Code blocks with syntax highlighting. The 21st.dev SDK uses the AI SDK with the `useChat` hook for this pattern.

### Tool Execution Card
**When:** An agent performs an action (read file, call API, run calculation).
**What:** Embedded card in the chat stream:
- Header: Tool name + status badge (running/success/error)
- Body: Collapsible input parameters + formatted result
- Footer: Duration, optional retry button on error

### Three-Panel Layout
**When:** Agent dashboards, chat applications with context.
**What:** Three columns: Navigation/Threads (240px) | Chat (flex) | Context/Preview (320px). Middle column is flexible. Side panels are collapsible. The 21st.dev Note Taker and Next.js Starter use this pattern.

### Skill Configuration Panel
**When:** Agent setup, system prompt configuration.
**What:** Sidebar or modal with:
- Text field for system prompt (max 4,000 characters per 21st.dev)
- Skill library with drag-and-drop assignment
- Environment variable editor (key-value pairs)
- Deploy button with status feedback

### Progressive Disclosure Card
**When:** Complex datasets, API responses, debug information.
**What:** Compact summary as the default view. Click/toggle reveals full details. Three tiers: Summary > Details > Raw Data.

### Form-Agent Hybrid
**When:** Form assistants, data entry with AI support.
**What:** Split screen: form on the left, chat on the right. Agent can populate form fields via tool call. User can manually override. The 21st.dev Form Autocomplete template demonstrates this pattern with React Hook Form + Zod + discriminated union schemas.

### Real-Time Status Dashboard
**When:** Monitoring agents, DevOps tools.
**What:** Dashboard with live updates via WebSocket/SSE. Color-coded status tiles (green/yellow/red). Log stream as a scrollable list. The 21st.dev Slack Monitor template as reference.

## Anti-Patterns

1. **God component** -- A single component that handles chat, tool visualization, form, and navigation simultaneously. Split into specialized subcomponents.
2. **Prop drilling for theme** -- Passing theme values through 5+ levels. Use context or CSS custom properties.
3. **Client-side everything** -- Marking everything as a client component. Use server components for static content, client components only for interactivity.
4. **Inline styles for layout** -- style={{ marginTop: 20 }} instead of consistent spacing tokens. Use Tailwind classes or token-based utilities.
5. **Modal for everything** -- Every piece of supplementary info as a modal. Prefer inline expansion, drawers, or panels. Modals only for interruptive actions.
6. **Uncontrolled state explosion** -- Every component has its own local state for global data. Use a central state store or server state (React Query/SWR).
7. **Hardcoded breakpoints** -- Pixel values directly in components. Define breakpoint tokens in the theme configuration.
8. **Missing error boundaries** -- An error in a subcomponent crashes the entire application. Place React error boundaries around critical areas.
9. **Tool results as JSON dump** -- Displaying raw API responses without formatting. Always present in a human-readable format.

## Checklist

- [ ] Every component has a typed props interface (TypeScript)
- [ ] Compound components for complex UI elements (Card, Dialog, Tabs)
- [ ] Variants with cva or a similar system, not conditional classes
- [ ] Chat messages differentiate by role (User, Assistant, System, Tool)
- [ ] Streaming rendering for agent responses implemented
- [ ] Tool calls have visual feedback (loading, success, error)
- [ ] Tool results are formatted, not raw JSON output
- [ ] Design tokens in three tiers: global, semantic, component
- [ ] Theme switch via CSS custom properties, not JS runtime
- [ ] Forms use Zod schemas for validation
- [ ] Server components as default, client components only when needed
- [ ] Container queries for component-based responsiveness
- [ ] Error boundaries around critical UI areas
- [ ] Mobile touch targets at least 44x44px
- [ ] Keyboard navigation for all interactive elements
- [ ] ARIA roles and labels for screen readers

## Cross-References

- `16-design-trends.md` -- Trends that influence component design (motion, dark mode)
- `17-ui-patterns.md` -- UI patterns that are implemented as components
- `18-visual-direction.md` -- Visual tokens (colors, typography, spacing) for the token system
- `06-accessibility.md` -- Accessibility requirements (if available)

## Sources

- **21st.dev Agent SDK** (21st.dev/agents/docs) -- Full documentation analyzed: Quickstart, Core Concepts (Agent, Tool, Skill, Sandbox, Thread, Relay), Agent Configuration, Tools and MCPs, System Prompts, Skills, Chat API (SSE Streaming), Backend Integration, Messages & History, Deploy (CLI), Sandboxes & Infrastructure, API Keys, Logs. 39 documentation pages.
- **21st.dev Templates** -- 11 templates analyzed: Next.js Starter (Chat UI with DuckDuckGo tool), Note Taker (Convex integration, three-panel), Lead Research Agent (Slack integration), Slack Monitor, BrowserUse Agent, Form Autocomplete (React Hook Form + Zod), Docs Assistant (llms.txt), Support Agent (Resend), Python Starter, Go Starter, Nia Chat (GitHub analysis).
- **Godly Featured Products** (godly.website) -- UI architecture of: Amie (calendar), Reflect (notes), Status (monitoring), Notion (docs), Linear (project management), Vercel (deploy). Style tags: Clean, Dark, Minimal, Motion.
- **Dribbble** (dribbble.com) -- Dashboard designs: Education Product Filko, Email Marketing Platform, Restaurant Management. Component patterns for dashboards and SaaS.
- **Behance** (behance.net) -- UX/UI projects: lifeOS AI Agents App (agent UI reference), SmileCare Web Platform (medical dashboard), Lifestyle App, Charging Stations App. Component structure and layout patterns.
