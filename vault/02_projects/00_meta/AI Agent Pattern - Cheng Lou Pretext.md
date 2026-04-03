# AI Agent Pattern — Cheng Lou (Pretext)

**Source:** Fireship - "He just crawled through hell to fix the browser…" (2026-04-02)  
**Video:** https://www.youtube.com/watch?v=vd14EElCRvs

---

## Who is Cheng Lou?

- Former **React Core team member** at Facebook
- Built **React Motion** (landmark animation library)
- Engineer at **Midjourney**
- Track record: Deep front-end infrastructure expertise

---

## The Problem

Building **Pretext** — a fast, accurate text measurement library for UI layouts.

**Challenge:** Measuring text dimensions in browsers triggers **layout reflows** — one of the most expensive DOM operations. Makes virtualized lists, masonry layouts, and text-heavy UIs painfully slow.

**Why it's hard:**
- Width: Can use Canvas API (outside DOM, no reflows) ✅
- Height: Requires custom algorithm for line-breaks across every browser + language combination ❌
- Testing matrix: Every browser × every language × every edge case = impossible for one person

---

## The AI Agent Pattern (The "Clanker" Method)

Cheng Lou's development approach:

> "He summoned a few clankers into a recursive hellscape and had them do the dirty work."

### Process

1. **AI writes** the line-break logic
2. **AI tests** it against actual text in actual browsers
3. **AI compares** results to expected output
4. **AI iterates** based on failures
5. **Repeat for weeks** until algorithm is solid

### Key Characteristics

| Aspect | Traditional Dev | AI Agent Pattern |
|--------|----------------|------------------|
| **Who codes** | Human writes all logic | AI generates, human directs |
| **Testing** | Manual or scripted | AI writes + runs tests autonomously |
| **Iteration** | Human reviews each change | AI iterates until criteria met |
| **Scale** | Limited by human time | Parallel agents, 24/7 grinding |
| **Suffering** | Human suffers | "Clankers begging for sweet release of death" 😄 |

---

## The Result

**Pretext API:**
```typescript
const prepared = pretext.prepare(text)  // breaks into segments, caches widths
const layout = prepared.layout()         // returns height + line count
// Zero DOM touches. Zero reflows.
```

**Impact:** Enables virtualized lists, masonry layouts, ASCII video rendering, and other text-heavy UIs that were previously too slow.

---

## Why This Matters for Us

### 1. **Validates Our Architecture**

Cheng Lou (React Core, Midjourney) used **exactly** the pattern we're building:

| Cheng Lou | OpenClaw |
|-----------|----------|
| Orchestrator (him) | Claw (main, qwen3.5:cloud) |
| Clankers (AI agents) | Junia, Iris, Emily, Jade |
| Recursive hellscape | Subagent spawning + concurrent execution |
| Write → Test → Compare → Iterate | Same loop, delegated to agents |

**This is not a toy pattern. This is how React Core engineers build foundational infrastructure in 2026.**

### 2. **When to Use This Pattern**

✅ **Good fit:**
- Large testing matrices (browser × language × edge cases)
- Iterative refinement (write, test, compare, repeat)
- Boring/grindy work (AI doesn't get tired)
- Complex algorithms where AI can propose + validate

❌ **Bad fit:**
- Simple one-off tasks (just do it yourself)
- High-stakes decisions (human judgment required)
- Creative direction (AI executes, human directs)

### 3. **Our Equivalent Projects**

| Project | AI Agent Opportunity |
|---------|---------------------|
| **YouTube Replier** | ✅ Already doing it — parallel workers |
| **Project Market OCR** | Emily could test qwen3-vl on 100s of catalog pages iteratively |
| **PerfumePrompt AI** | Iris could generate + evaluate 100s of prompt variants |
| **Web Scrapers** | Junia could write + test scrapers for 20+ sites in parallel |

---

## Quotes to Remember

> "Crawled through the depths of hell to bring us Pretext"

> "He'd have them write the line break logic, then test it against actual text in actual browsers and compare the results. He then had them repeat this process for a few weeks until the algorithm was solid. And the clankers were begging for the sweet release of death."

> "Whether Pretext becomes the foundation Chang Lou thinks it will or not, at the very least it's proof that the browser doesn't have to own text measurement anymore."

**Our corollary:** *We don't have to own the work anymore. Agents do the work. We direct.*

---

## Action Items

- [ ] Use this pattern for Project Market OCR testing (Emily + Junia parallel)
- [ ] Apply to PerfumePrompt AI prompt optimization (Iris + Jade)
- [ ] Document in AGENTS.md as "The Clanker Pattern"
- [ ] Reference when Edy questions spawning multiple agents

---

**Tags:** #ai-agents #orchestration #pattern #cheng-lou #pretext #react #infrastructure

**Created:** 2026-04-03  
**Status:** Active pattern to apply
