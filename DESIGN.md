---
name: MiroFish
description: AI Prediction Engine that turns any bet into a probability report with swarm intelligence
colors:
  primary: "#00d4ff"
  secondary: "#7c3aed"
  accent: "#f59e0b"
  success: "#22c55e"
  danger: "#ef4444"
  ink: "#171717"
  text: "#e2e8f0"
  text-dim: "#94a3b8"
  canvas: "#0a0a0f"
  canvas-soft: "#12121a"
  hairline: "#2a2a3a"
typography:
  display:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "clamp(2.5rem, 6vw, 4.5rem)"
    fontWeight: 900
    lineHeight: 1.1
  body:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "JetBrains Mono, monospace"
    fontSize: ".85rem"
    fontWeight: 500
rounded:
  sm: "8px"
  lg: "12px"
  pill: "100px"
spacing:
  xs: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "#ffffff"
    borderColor: "{colors.secondary}"
    rounded: "{rounded.pill}"
    padding: "1rem 2rem"
    typography: "Inter 600 1rem"
  card:
    backgroundColor: "{colors.canvas-soft}"
    borderRadius: "{rounded.sm}"
    padding: "{spacing.xl}"
---

# Design System: MiroFish

## 1. Overview

**Creative North Star: "The Neural Control Room"**

MiroFish operates at the intersection of real-time data and AI precision. The interface simulates a high-stakes trading floor where live probability flows are the only decoration. It feels like monitoring a mission control panel—every element serves the single purpose of delivering edge. The design has the authority of a quantitative analyst's dashboard, not a SaaS landing page.

Anti-references: Not generic AI tool marketing, not SaaS cream aesthetic, not crypto neon, not sports betting flash.

**Key Characteristics:**
- Every visual element conveys "precision" and "edge-finding"
- Gray text never appears on colored surfaces
- No decorative gradients on text—gradients only appear as atmospheric backdrops
- Cards are data containers, not decoration; never nested
- Monospace type signals "technical data" exclusively

## 2. Colors

The palette operates in committed mode—cyan carries 40% of the surface as the primary signal, with purple as the secondary accent for depth and sophistication.

### Primary
- **Signal Cyan** (`#00d4ff`): Primary CTA, metric highlights, live indicators. Used for high-confidence predictions and active states.

### Secondary
- **Deep Purple** (`#7c3aed`): Gradient partner, supporting accents, secondary actions. Adds sophistication to the technical palette.

### Neutral
- **Ink** (`#171717`): Never used; reserved for light-mode variant
- **Off-White** (`#e2e8f0`): Primary body text on dark surfaces
- **Dim Gray** (`#94a3b8`): Secondary text, inactive states
- **Charcoal** (`#0a0a0f`): Page background, the "control room" canvas
- **Graphite** (`#12121a`): Card surfaces, modal backgrounds
- **Hairline** (`#2a2a3a`): Card borders, dividers

### Named Rules
**The Control Room Rule.** Backgrounds are dark by default; light only enters as computed values or active states. No decorative light mode toggle.

**The Single Spotlight Rule.** One saturated color (cyan) dominates; purple is strictly secondary. Combined gradients appear only as hero backdrops, never miniaturized.

## 3. Typography

**Display Font:** Inter (geometric sans with slight warmth)
**Body Font:** Inter (same family for cohesive system)
**Label/Mono Font:** JetBrains Mono (for technical data)

**Character:** Geometric precision without coldness—Inter provides the corporate-tech authority while Mono delivers the "live data feed" feel.

### Hierarchy
- **Display** (900, `clamp(2.5rem, 6vw, 4.5rem)`, 1.1): Hero headlines, metric callouts. Aggressive negative tracking avoided.
- **Headline** (700, 1.25rem, 1.3): Section titles, card headings
- **Body** (400, 1rem, 1.6): Copy, explanations. Capped at 65-75ch
- **Label** (500, .85rem, 1.4, monospace): Technical data, terminal output, small caps effect via font choice

### Named Rules
**The Mono Signal Rule.** JetBrains Mono appears only on technical data—live tickers, API stats, terminal simulations. Never for body copy.

## 4. Elevation

The system uses **flat-by-default with tonal layering**. Cards sit on the page separated by hairline borders and slightly elevated Y-position (2-4px gap). Shadows are subtle insets and soft outer glows—never heavy drops that scream "SaaS template."

### Shadow Vocabulary
- **Inset Hairline**: `inset 0 0 0 1px rgba(255,255,255,0.05)` - Card edge definition
- **Card Glow**: `0 8px 32px rgba(0,212,255,0.1)` - Subtle lift under featured cards

## 5. Components

### Buttons
- **Shape:** Subtle pill (`100px` radius) for primary, `8px` for secondary
- **Primary:** Cyan to purple gradient fill, white text, `1rem 2rem` padding
- **Hover / Focus:** `-2px translateY` lift, glow intensifies
- **Secondary:** Transparent with hairline border, text-color fill on hover

### Cards
- **Corner Style:** `8px` radius (tight, technical)
- **Background:** `#12121a` (Graphite)
- **Shadow Strategy:** Flat with hairline border, slight Y-gap for separation
- **Border:** `1px solid rgba(255,255,255,0.05)`
- **Internal Padding:** `32px` (generous for breathing room)

### Inputs / Fields
- **Style:** Not currently implemented
- **Focus:** Planned as inset glow with cyan border

### Navigation
- **Style:** Transparent background with blur, horizontal layout
- **Typography:** Small caps via letter-spacing, `0.85rem` Inter
- **Active State:** Full underline or indicator bar, not color change alone

### Signature Component: Live Ticker
- **Style:** Pills showing active metrics
- **Animation:** Pulse dot (success green) with 1s ease-out
- **Typography:** Monospace labels for technical feel

## 6. Do's and Don'ts

### Do:
- **Do** use monospace for live data feeds, API stats, and technical labels
- **Do** keep body line length at 65-75ch for readability
- **Do** use the cyan-purple gradient only as hero backdrop or primary CTA
- **Do** separate cards with whitespace, not nested borders or shadows

### Don't:
- **Don't** use gradient text (violates impeccable absolute ban)
- **Don't** use gray (`#94a3b8`) text on colored card backgrounds
- **Don't** create nested card grids (the "identical card grid" anti-pattern)
- **Don't** use bounce or elastic easing (feels dated)
- **Don't** use Inter everywhere without purpose—consider a more distinctive alternative
- **Don't** animate CSS layout properties (width, height, margin)