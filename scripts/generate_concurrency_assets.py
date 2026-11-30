#!/usr/bin/env python3
"""Generate polished, accessible, responsive SVG infographics for Backend Concurrency and Synchronization.
All text elements strictly respect container bounds with explicit multi-line tspan wrapping,
calculated safe margins, and zero text-path or text-border collisions.
"""

from pathlib import Path
import xml.etree.ElementTree as ET

ASSETS_DIR = Path("source/backend/assets")
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

COMMON_DEFS = """
  <defs>
    <style>
      :root {
        --diagram-bg: #f8fafc;
        --diagram-surface: #ffffff;
        --diagram-surface-subtle: #f1f5f9;
        --diagram-text: #0f172a;
        --diagram-muted: #526176;
        --diagram-border: #cbd5e1;
        --diagram-line: #64748b;
        --diagram-accent: #0f6cbd;
        --diagram-accent-bg: #eff6ff;
        --diagram-accent-border: #bfdbfe;
        --diagram-success: #059669;
        --diagram-success-bg: #ecfdf5;
        --diagram-success-border: #6ee7b7;
        --diagram-warning: #b45309;
        --diagram-warning-bg: #fffbeb;
        --diagram-warning-border: #fcd34d;
        --diagram-danger: #dc2626;
        --diagram-danger-bg: #fef2f2;
        --diagram-danger-border: #fca5a5;
        --diagram-purple: #7c3aed;
        --diagram-purple-bg: #f5f3ff;
        --diagram-purple-border: #ddd6fe;
      }
      @media (prefers-color-scheme: dark) {
        :root {
          --diagram-bg: #0f172a;
          --diagram-surface: #1e293b;
          --diagram-surface-subtle: #172437;
          --diagram-text: #f1f5f9;
          --diagram-muted: #94a3b8;
          --diagram-border: #334155;
          --diagram-line: #94a3b8;
          --diagram-accent: #93c5fd;
          --diagram-accent-bg: #172b45;
          --diagram-accent-border: #315782;
          --diagram-success: #6ee7b7;
          --diagram-success-bg: #102c29;
          --diagram-success-border: #246a54;
          --diagram-warning: #fcd34d;
          --diagram-warning-bg: #34260f;
          --diagram-warning-border: #815d20;
          --diagram-danger: #f87171;
          --diagram-danger-bg: #371717;
          --diagram-danger-border: #7f1d1d;
          --diagram-purple: #c4b5fd;
          --diagram-purple-bg: #261b40;
          --diagram-purple-border: #5b21b6;
        }
      }
      :root[data-theme="dark"], svg[data-theme="dark"], [data-theme="dark"] svg {
        --diagram-bg: #0f172a;
        --diagram-surface: #1e293b;
        --diagram-surface-subtle: #172437;
        --diagram-text: #f1f5f9;
        --diagram-muted: #94a3b8;
        --diagram-border: #334155;
        --diagram-line: #94a3b8;
        --diagram-accent: #93c5fd;
        --diagram-accent-bg: #172b45;
        --diagram-accent-border: #315782;
        --diagram-success: #6ee7b7;
        --diagram-success-bg: #102c29;
        --diagram-success-border: #246a54;
        --diagram-warning: #fcd34d;
        --diagram-warning-bg: #34260f;
        --diagram-warning-border: #815d20;
        --diagram-danger: #f87171;
        --diagram-danger-bg: #371717;
        --diagram-danger-border: #7f1d1d;
        --diagram-purple: #c4b5fd;
        --diagram-purple-bg: #261b40;
        --diagram-purple-border: #5b21b6;
      }
      @media (prefers-reduced-motion: reduce) {
        .animated-flow {
          animation: none !important;
        }
      }
      .animated-flow {
        stroke-dasharray: 6 6;
        animation: flowAnimation 25s linear infinite;
      }
      @keyframes flowAnimation {
        to {
          stroke-dashoffset: -120;
        }
      }
    </style>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-line)" />
    </marker>
    <marker id="arrow-accent" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)" />
    </marker>
    <marker id="arrow-success" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-success)" />
    </marker>
    <marker id="arrow-danger" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-danger)" />
    </marker>
  </defs>
"""

def generate_topic_map():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 500" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">Backend Concurrency and Synchronization Architecture Map</title>
  <desc id="desc">Four architectural quadrants of backend concurrency: Hardware and Scheduling, In-Memory Synchronization Primitives, Execution Architectures and Decoupling, and Distributed State and Resilience.</desc>
__COMMON_DEFS__
  <!-- Background -->
  <rect width="960" height="500" fill="var(--diagram-bg)" rx="12" />

  <!-- Header Banner -->
  <g transform="translate(30, 20)">
    <rect width="900" height="52" rx="8" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    <text x="24" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="17" font-weight="700" fill="var(--diagram-text)">Backend Concurrency &amp; Synchronization Architecture</text>
    <text x="640" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="600" fill="var(--diagram-accent)">Production Engineering Map</text>
  </g>

  <!-- Quadrant 1: Hardware & Execution Models -->
  <g transform="translate(30, 88)">
    <rect width="435" height="188" rx="8" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    <rect x="0" y="0" width="435" height="32" rx="8" fill="var(--diagram-accent-bg)" />
    <path d="M 0 24 L 0 32 L 435 32 L 435 24 Z" fill="var(--diagram-accent-bg)" />
    <text x="16" y="21" font-family="system-ui, -apple-system, sans-serif" font-size="13.5" font-weight="700" fill="var(--diagram-accent)">1. Hardware &amp; CPU Scheduling Models</text>

    <!-- Item 1.1 -->
    <rect x="16" y="44" width="403" height="62" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <circle cx="34" cy="75" r="10" fill="var(--diagram-accent)" />
    <text x="34" y="79" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="700" fill="var(--diagram-surface)">01</text>
    <text x="54" y="62" font-family="system-ui, -apple-system, sans-serif" font-size="12.5" font-weight="600" fill="var(--diagram-text)">Concurrency vs. Parallelism</text>
    <text x="54" y="79" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-muted)">
      <tspan x="54" dy="0">Single-core time slicing vs. multi-core</tspan>
      <tspan x="54" dy="14">simultaneous hardware execution</tspan>
    </text>

    <!-- Item 1.2 -->
    <rect x="16" y="114" width="403" height="62" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <circle cx="34" cy="145" r="10" fill="var(--diagram-danger)" />
    <text x="34" y="149" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="700" fill="#ffffff">02</text>
    <text x="54" y="132" font-family="system-ui, -apple-system, sans-serif" font-size="12.5" font-weight="600" fill="var(--diagram-text)">Race Conditions &amp; Lost Updates</text>
    <text x="54" y="149" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-muted)">
      <tspan x="54" dy="0">Interleaved read-modify-write memory hazards</tspan>
      <tspan x="54" dy="14">and silent data corruption</tspan>
    </text>
  </g>

  <!-- Quadrant 2: In-Process Synchronization Primitives -->
  <g transform="translate(495, 88)">
    <rect width="435" height="188" rx="8" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    <rect x="0" y="0" width="435" height="32" rx="8" fill="var(--diagram-purple-bg)" />
    <path d="M 0 24 L 0 32 L 435 32 L 435 24 Z" fill="var(--diagram-purple-bg)" />
    <text x="16" y="21" font-family="system-ui, -apple-system, sans-serif" font-size="13.5" font-weight="700" fill="var(--diagram-purple)">2. In-Memory Synchronization Primitives</text>

    <!-- Item 2.1 & 2.2 -->
    <rect x="16" y="44" width="195" height="62" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="24" y="64" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="600" fill="var(--diagram-text)">03. Mutex &amp; Critical Section</text>
    <text x="24" y="81" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="var(--diagram-muted)">
      <tspan x="24" dy="0">Exclusive lock ensuring single</tspan>
      <tspan x="24" dy="13">thread entry at any time</tspan>
    </text>

    <rect x="224" y="44" width="195" height="62" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="232" y="64" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="600" fill="var(--diagram-danger)">04. Deadlock Prevention</text>
    <text x="232" y="81" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="var(--diagram-muted)">
      <tspan x="232" dy="0">Breaking circular wait via</tspan>
      <tspan x="232" dy="13">global lock ordering</tspan>
    </text>

    <!-- Item 2.3 & 2.4 -->
    <rect x="16" y="114" width="195" height="62" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="24" y="134" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="600" fill="var(--diagram-text)">05. Counting Semaphores</text>
    <text x="24" y="151" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="var(--diagram-muted)">
      <tspan x="24" dy="0">Bounded capacity pool</tspan>
      <tspan x="24" dy="13">distributing finite permits</tspan>
    </text>

    <rect x="224" y="114" width="195" height="62" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="232" y="134" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="600" fill="var(--diagram-success)">06. Atomic Ops &amp; CAS</text>
    <text x="232" y="151" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="var(--diagram-muted)">
      <tspan x="232" dy="0">Lock-free hardware</tspan>
      <tspan x="232" dy="13">Compare-And-Swap</tspan>
    </text>
  </g>

  <!-- Quadrant 3: Execution & Decoupling -->
  <g transform="translate(30, 290)">
    <rect width="435" height="190" rx="8" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    <rect x="0" y="0" width="435" height="32" rx="8" fill="var(--diagram-accent-bg)" />
    <path d="M 0 24 L 0 32 L 435 32 L 435 24 Z" fill="var(--diagram-accent-bg)" />
    <text x="16" y="21" font-family="system-ui, -apple-system, sans-serif" font-size="13.5" font-weight="700" fill="var(--diagram-accent)">3. Execution Architectures &amp; Decoupling</text>

    <!-- Item 3.1 -->
    <rect x="16" y="44" width="403" height="62" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <circle cx="34" cy="75" r="10" fill="var(--diagram-accent)" />
    <text x="34" y="79" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="700" fill="var(--diagram-surface)">07</text>
    <text x="54" y="62" font-family="system-ui, -apple-system, sans-serif" font-size="12.5" font-weight="600" fill="var(--diagram-text)">Process, Thread &amp; Async Models</text>
    <text x="54" y="79" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-muted)">
      <tspan x="54" dy="0">Isolation, shared memory, and cooperative</tspan>
      <tspan x="54" dy="14">scheduling, including event-loop I/O</tspan>
    </text>

    <!-- Item 3.2 -->
    <rect x="16" y="114" width="403" height="62" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <circle cx="34" cy="145" r="10" fill="var(--diagram-accent)" />
    <text x="34" y="149" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="700" fill="var(--diagram-surface)">08</text>
    <text x="54" y="132" font-family="system-ui, -apple-system, sans-serif" font-size="12.5" font-weight="600" fill="var(--diagram-text)">Producer-Consumer Queue Pattern</text>
    <text x="54" y="149" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-muted)">
      <tspan x="54" dy="0">Rate decoupling, bounded queue buffering,</tspan>
      <tspan x="54" dy="14">and backpressure protection against OOM</tspan>
    </text>
  </g>

  <!-- Quadrant 4: Distributed State & Resilience -->
  <g transform="translate(495, 290)">
    <rect width="435" height="190" rx="8" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    <rect x="0" y="0" width="435" height="32" rx="8" fill="var(--diagram-success-bg)" />
    <path d="M 0 24 L 0 32 L 435 32 L 435 24 Z" fill="var(--diagram-success-bg)" />
    <text x="16" y="21" font-family="system-ui, -apple-system, sans-serif" font-size="13.5" font-weight="700" fill="var(--diagram-success)">4. Distributed State &amp; Resilience</text>

    <!-- Item 4.1 -->
    <rect x="16" y="44" width="403" height="42" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="24" y="61" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="600" fill="var(--diagram-text)">09. Pessimistic vs. Optimistic Locking</text>
    <text x="24" y="76" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="var(--diagram-muted)">SELECT FOR UPDATE exclusive locks vs. version checks</text>

    <!-- Item 4.2 -->
    <rect x="16" y="92" width="403" height="42" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="24" y="109" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="600" fill="var(--diagram-text)">10. Distributed Locks &amp; Fencing Tokens</text>
    <text x="24" y="124" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="var(--diagram-muted)">Monotonic tokens preventing stale writes across GC pauses</text>

    <!-- Item 4.3 -->
    <rect x="16" y="140" width="403" height="42" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="24" y="157" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="600" fill="var(--diagram-text)">11. API Idempotency Keys &amp; Retries</text>
    <text x="24" y="172" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="var(--diagram-muted)">Atomic deduplication cache ensuring exactly-once mutations</text>
  </g>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def generate_concurrency_vs_parallelism():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 420" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">Concurrency vs Parallelism: Single-Core Time Slicing vs Multi-Core Execution</title>
  <desc id="desc">Comparison diagram showing Concurrency on a single CPU core interleaving tasks rapidly over time, versus Parallelism running tasks simultaneously on multiple physical CPU hardware cores.</desc>
__COMMON_DEFS__
  <!-- Background -->
  <rect width="960" height="420" fill="var(--diagram-bg)" rx="12" />

  <!-- Left Card: Concurrency -->
  <g transform="translate(30, 24)">
    <rect width="435" height="372" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    
    <!-- Header -->
    <rect x="0" y="0" width="435" height="52" rx="10" fill="var(--diagram-accent-bg)" />
    <path d="M 0 40 L 0 52 L 435 52 L 435 40 Z" fill="var(--diagram-accent-bg)" />
    <text x="20" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-accent)">Concurrency (Single Core)</text>
    <rect x="330" y="14" width="85" height="24" rx="12" fill="var(--diagram-surface)" stroke="var(--diagram-accent-border)" stroke-width="1" />
    <text x="372.5" y="30" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="var(--diagram-accent)">Interleaved</text>

    <!-- Description -->
    <text x="20" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="12.5" fill="var(--diagram-text)">
      <tspan x="20" dy="0">One CPU core handles multiple tasks by rapidly switching</tspan>
      <tspan x="20" dy="18">context. Tasks take turns so fast it appears simultaneous,</tspan>
      <tspan x="20" dy="18">though only one task runs per physical clock cycle.</tspan>
    </text>

    <!-- Visual Architecture: CPU Core 1 -->
    <g transform="translate(137.5, 145)">
      <rect width="160" height="42" rx="8" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-line)" stroke-width="1.5" />
      <text x="80" y="26" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="700" fill="var(--diagram-text)">CPU Core 1</text>
    </g>

    <!-- Time axis label & context-switch badge -->
    <text x="20" y="230" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="var(--diagram-muted)">Time Axis →</text>
    <text x="415" y="230" text-anchor="end" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="600" fill="var(--diagram-accent)">Rapid Context Switching</text>

    <!-- Arrow down from CPU Core 1 directly connecting to timeline track -->
    <line x1="217.5" y1="187" x2="217.5" y2="236" stroke="var(--diagram-line)" stroke-width="1.5" stroke-dasharray="3 3" marker-end="url(#arrow)" />

    <!-- Timeline Track & Interleaved Slices -->
    <g transform="translate(20, 240)">
      <rect width="395" height="44" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1.2" />
      
      <!-- Slices -->
      <g transform="translate(4, 5)">
        <rect x="0" y="0" width="61" height="34" rx="4" fill="#0f172a" />
        <text x="30.5" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="#ffffff">Task A</text>

        <rect x="65" y="0" width="61" height="34" rx="4" fill="#64748b" />
        <text x="95.5" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="#ffffff">Task B</text>

        <rect x="130" y="0" width="61" height="34" rx="4" fill="#0f172a" />
        <text x="160.5" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="#ffffff">Task A</text>

        <rect x="195" y="0" width="61" height="34" rx="4" fill="#64748b" />
        <text x="225.5" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="#ffffff">Task B</text>

        <rect x="260" y="0" width="61" height="34" rx="4" fill="#0f172a" />
        <text x="290.5" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="#ffffff">Task A</text>

        <rect x="325" y="0" width="62" height="34" rx="4" fill="#64748b" />
        <text x="356" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="#ffffff">Task B</text>
      </g>
    </g>

    <!-- Legend & note -->
    <g transform="translate(20, 316)">
      <rect width="395" height="36" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <circle cx="20" cy="18" r="6" fill="#0f172a" />
      <text x="32" y="22" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="500" fill="var(--diagram-text)">Task A</text>
      <circle cx="95" cy="18" r="6" fill="#64748b" />
      <text x="107" y="22" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="500" fill="var(--diagram-text)">Task B</text>
      <text x="175" y="22" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="var(--diagram-muted)">Deals with a lot of things at once</text>
    </g>
  </g>

  <!-- Right Card: Parallelism -->
  <g transform="translate(495, 24)">
    <rect width="435" height="372" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    
    <!-- Header -->
    <rect x="0" y="0" width="435" height="52" rx="10" fill="var(--diagram-purple-bg)" />
    <path d="M 0 40 L 0 52 L 435 52 L 435 40 Z" fill="var(--diagram-purple-bg)" />
    <text x="20" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-purple)">Parallelism (Multi-Core)</text>
    <rect x="315" y="14" width="100" height="24" rx="12" fill="var(--diagram-surface)" stroke="var(--diagram-purple-border)" stroke-width="1" />
    <text x="365" y="30" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="var(--diagram-purple)">Simultaneous</text>

    <!-- Description -->
    <text x="20" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="12.5" fill="var(--diagram-text)">
      <tspan x="20" dy="0">Multiple CPU cores each execute an independent task stream.</tspan>
      <tspan x="20" dy="18">The tasks genuinely execute at the exact same physical instant.</tspan>
      <tspan x="20" dy="18">Requires multi-core hardware infrastructure.</tspan>
    </text>

    <!-- Visual Architecture: 2 Cores -->
    <g transform="translate(30, 145)">
      <!-- Core 1 -->
      <rect x="25" y="0" width="140" height="42" rx="8" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-line)" stroke-width="1.5" />
      <text x="95" y="26" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="700" fill="var(--diagram-text)">CPU Core 1</text>
      
      <!-- Core 2 -->
      <rect x="210" y="0" width="140" height="42" rx="8" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-line)" stroke-width="1.5" />
      <text x="280" y="26" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="700" fill="var(--diagram-text)">CPU Core 2</text>
    </g>

    <!-- Arrows down directly connecting to task boxes -->
    <line x1="125" y1="187" x2="125" y2="236" stroke="var(--diagram-line)" stroke-width="1.5" stroke-dasharray="3 3" marker-end="url(#arrow)" />
    <line x1="310" y1="187" x2="310" y2="236" stroke="var(--diagram-line)" stroke-width="1.5" stroke-dasharray="3 3" marker-end="url(#arrow)" />

    <!-- Simultaneous Tasks -->
    <g transform="translate(30, 240)">
      <rect x="15" y="0" width="160" height="44" rx="6" fill="#0f172a" />
      <text x="95" y="27" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="#ffffff">Task A Running</text>

      <rect x="200" y="0" width="160" height="44" rx="6" fill="#64748b" />
      <text x="280" y="27" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="#ffffff">Task B Running</text>
    </g>

    <!-- Note & footer -->
    <g transform="translate(20, 316)">
      <rect width="395" height="36" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="197.5" y="22" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="600" fill="var(--diagram-purple)">Both execute at the exact same physical clock cycle</text>
    </g>
  </g>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def generate_race_condition_timeline():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 420" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">Race Condition and Lost Update Hazard</title>
  <desc id="desc">Step-by-step memory hazard timeline showing Thread A and Thread B reading a shared counter at 0, computing increments, and both writing 1, resulting in a lost update.</desc>
__COMMON_DEFS__
  <!-- Background -->
  <rect width="960" height="420" fill="var(--diagram-bg)" rx="12" />

  <!-- Main Canvas Card -->
  <g transform="translate(30, 20)">
    <rect width="900" height="380" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />

    <!-- Header -->
    <text x="24" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-text)">Race Conditions and the Lost Update Problem</text>
    <text x="24" y="50" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-muted)">Two concurrent threads read identical state, compute independently, and overwrite each other. One update disappears.</text>

    <!-- Thread Labels -->
    <rect x="60" y="70" width="220" height="30" rx="6" fill="var(--diagram-accent-bg)" stroke="var(--diagram-accent-border)" stroke-width="1" />
    <text x="170" y="90" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="var(--diagram-accent)">Thread A (Worker 1)</text>

    <!-- Shared Memory Box (Initial) -->
    <rect x="360" y="64" width="180" height="42" rx="6" fill="#0f172a" stroke="var(--diagram-border)" stroke-width="1.5" />
    <text x="450" y="82" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="#94a3b8">Shared Variable</text>
    <text x="450" y="99" text-anchor="middle" font-family="ui-monospace, monospace" font-size="14" font-weight="700" fill="#ffffff">counter = 0</text>

    <rect x="620" y="70" width="220" height="30" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="730" y="90" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="var(--diagram-text)">Thread B (Worker 2)</text>

    <!-- Timeline Step 1: Read -->
    <g transform="translate(0, 118)">
      <!-- Thread A Read -->
      <rect x="60" y="0" width="220" height="34" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="170" y="22" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" fill="var(--diagram-text)">READ counter = 0</text>

      <!-- Thread B Read -->
      <rect x="620" y="0" width="220" height="34" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="730" y="22" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" fill="var(--diagram-text)">READ counter = 0</text>
    </g>

    <!-- Read Connecting Arrows (Directly from READ cards to Shared Variable) -->
    <line x1="280" y1="128" x2="354" y2="92" stroke="var(--diagram-line)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#arrow)" />
    <line x1="620" y1="128" x2="546" y2="92" stroke="var(--diagram-line)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#arrow)" />

    <!-- Timeline Step 2: Compute -->
    <g transform="translate(0, 162)">
      <!-- Thread A Compute -->
      <rect x="60" y="0" width="220" height="34" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="170" y="22" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" fill="var(--diagram-text)">Compute: 0 + 1 = 1</text>

      <!-- Thread B Compute -->
      <rect x="620" y="0" width="220" height="34" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="730" y="22" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" fill="var(--diagram-text)">Compute: 0 + 1 = 1</text>
    </g>

    <!-- Timeline Step 3: Concurrent Write -->
    <g transform="translate(0, 206)">
      <!-- Thread A Write -->
      <rect x="60" y="0" width="220" height="38" rx="6" fill="#0f172a" />
      <text x="170" y="24" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="#ffffff">WRITE counter = 1</text>

      <!-- Thread B Write -->
      <rect x="620" y="0" width="220" height="38" rx="6" fill="#0f172a" />
      <text x="730" y="24" text-anchor="middle" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="#ffffff">WRITE counter = 1</text>
    </g>

    <!-- Shared Memory Box (Final Result) -->
    <g transform="translate(360, 203)">
      <rect width="180" height="44" rx="6" fill="#0f172a" stroke="var(--diagram-danger)" stroke-width="2" />
      <text x="90" y="18" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#fca5a5">Final State (Corrupted)</text>
      <text x="90" y="36" text-anchor="middle" font-family="ui-monospace, monospace" font-size="15" font-weight="700" fill="#ffffff">counter = 1</text>
    </g>

    <!-- Write Connecting Arrows (Horizontal direct lines into Final State) -->
    <line x1="280" y1="225" x2="354" y2="225" stroke="var(--diagram-danger)" stroke-width="2" marker-end="url(#arrow-danger)" />
    <line x1="620" y1="225" x2="546" y2="225" stroke="var(--diagram-danger)" stroke-width="2" marker-end="url(#arrow-danger)" />

    <!-- Result & Impact Banner -->
    <g transform="translate(60, 276)">
      <rect width="780" height="84" rx="8" fill="var(--diagram-danger-bg)" stroke="var(--diagram-danger-border)" stroke-width="1.5" />
      <text x="24" y="26" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="var(--diagram-danger)">Expected: counter = 2 | Actual Got: counter = 1</text>
      <text x="24" y="47" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" fill="var(--diagram-text)">
        <tspan x="24" dy="0">Failure Impact: Exactly one increment silently disappeared. This hazard causes</tspan>
        <tspan x="24" dy="18">oversold inventory stockouts, double-booked seats, and financial discrepancies.</tspan>
      </text>
    </g>
  </g>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def generate_mutex_and_deadlock():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 420" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">Mutex Locks and Deadlock Prevention Architecture</title>
  <desc id="desc">Left side illustrates a Mutex Lock ensuring mutual exclusion inside a critical section. Right side illustrates a Circular Wait Deadlock condition and the lock-ordering resolution.</desc>
__COMMON_DEFS__
  <!-- Background -->
  <rect width="960" height="420" fill="var(--diagram-bg)" rx="12" />

  <!-- Left Card: Mutex Lock -->
  <g transform="translate(30, 20)">
    <rect width="435" height="380" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    
    <!-- Header -->
    <rect x="0" y="0" width="435" height="50" rx="10" fill="var(--diagram-accent-bg)" />
    <path d="M 0 38 L 0 50 L 435 50 L 435 38 Z" fill="var(--diagram-accent-bg)" />
    <text x="20" y="31" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-accent)">Concept 03: Mutex Lock</text>

    <!-- Description -->
    <text x="20" y="74" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-text)">
      <tspan x="20" dy="0">A Mutex (Mutual Exclusion) ensures only one thread</tspan>
      <tspan x="20" dy="17">enters the Critical Section at any time. Other threads wait</tspan>
      <tspan x="20" dy="17">at the boundary until the lock holder releases it.</tspan>
    </text>

    <!-- Visual Architecture -->
    <g transform="translate(20, 135)">
      <!-- Waiting Thread B -->
      <g transform="translate(10, 30)">
        <circle cx="28" cy="28" r="26" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-line)" stroke-width="1.5" />
        <text x="28" y="33" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="var(--diagram-text)">B</text>
        <text x="28" y="70" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="var(--diagram-danger)">Blocked</text>
      </g>

      <!-- Blocked line -->
      <line x1="68" y1="58" x2="160" y2="58" stroke="var(--diagram-danger)" stroke-width="2" stroke-dasharray="4 4" />
      <circle cx="114" cy="58" r="10" fill="var(--diagram-danger)" />
      <text x="114" y="62" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="700" fill="#ffffff">✕</text>

      <!-- Critical Section Box with Thread A inside -->
      <g transform="translate(170, 0)">
        <rect width="215" height="120" rx="8" fill="#0f172a" stroke="var(--diagram-accent)" stroke-width="2" />
        <text x="107.5" y="24" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="#ffffff">Critical Section</text>
        <text x="107.5" y="42" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#93c5fd">Protected Memory Access</text>

        <!-- Active Thread A inside -->
        <circle cx="107.5" cy="76" r="22" fill="var(--diagram-accent)" />
        <text x="107.5" y="81" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="var(--diagram-surface)">A</text>
      </g>
    </g>

    <!-- Bottom note -->
    <g transform="translate(20, 290)">
      <rect width="395" height="70" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="16" y="20" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="var(--diagram-text)">Guarantees &amp; Trade-offs:</text>
      <text x="16" y="38" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-muted)">
        <tspan x="16" dy="0">• Enforces strict serial execution of the critical path.</tspan>
        <tspan x="16" dy="16">• High thread contention introduces queuing latency.</tspan>
      </text>
    </g>
  </g>

  <!-- Right Card: Deadlocks -->
  <g transform="translate(495, 20)">
    <rect width="435" height="380" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    
    <!-- Header -->
    <rect x="0" y="0" width="435" height="50" rx="10" fill="var(--diagram-danger-bg)" />
    <path d="M 0 38 L 0 50 L 435 50 L 435 38 Z" fill="var(--diagram-danger-bg)" />
    <text x="20" y="31" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-danger)">Concept 04: Deadlock &amp; Prevention</text>

    <!-- Description -->
    <text x="20" y="74" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-text)">
      <tspan x="20" dy="0">Deadlock occurs when Thread A holds Lock 1 and requests</tspan>
      <tspan x="20" dy="17">Lock 2, while Thread B holds Lock 2 and requests Lock 1.</tspan>
      <tspan x="20" dy="17">Both threads freeze forever in a circular dependency.</tspan>
    </text>

    <!-- Visual Architecture: Deadlock Cycle -->
    <g transform="translate(20, 135)">
      <!-- Thread A -->
      <circle cx="60" cy="50" r="24" fill="#0f172a" />
      <text x="60" y="55" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="#ffffff">Thread A</text>

      <!-- Lock 1 held by A -->
      <rect x="135" y="8" width="75" height="28" rx="4" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-line)" stroke-width="1" />
      <text x="172.5" y="26" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="600" fill="var(--diagram-text)">Lock 1</text>
      <!-- line from A to Lock 1 -->
      <line x1="84" y1="40" x2="135" y2="24" stroke="var(--diagram-line)" stroke-width="1.5" />

      <!-- Lock 2 held by B -->
      <rect x="185" y="66" width="75" height="28" rx="4" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-line)" stroke-width="1" />
      <text x="222.5" y="84" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="600" fill="var(--diagram-text)">Lock 2</text>
      <!-- line from B to Lock 2 -->
      <line x1="311" y1="60" x2="260" y2="78" stroke="var(--diagram-line)" stroke-width="1.5" />

      <!-- Thread B -->
      <circle cx="335" cy="50" r="24" fill="#64748b" />
      <text x="335" y="55" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="#ffffff">Thread B</text>

      <!-- Circular waiting arrows -->
      <path d="M 210 22 C 260 22 315 31 325 36" fill="none" stroke="var(--diagram-danger)" stroke-width="1.5" stroke-dasharray="3 3" marker-end="url(#arrow-danger)" />
      <path d="M 185 80 C 130 80 85 71 70 66" fill="none" stroke="var(--diagram-danger)" stroke-width="1.5" stroke-dasharray="3 3" marker-end="url(#arrow-danger)" />
    </g>

    <!-- Bottom note: Resolution -->
    <g transform="translate(20, 290)">
      <rect width="395" height="70" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-success)" stroke-width="1.5" />
      <text x="16" y="20" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="var(--diagram-success)">Definitive Fix: Global Lock Ordering</text>
      <text x="16" y="38" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-text)">
        <tspan x="16" dy="0">Always acquire shared locks in an identical sequence:</tspan>
        <tspan x="16" dy="16" font-family="ui-monospace, monospace" font-size="10" font-weight="600">Lock(A) then Lock(B). Never invert acquisition order.</tspan>
      </text>
    </g>
  </g>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def generate_semaphore_permit_pool():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 420" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">Semaphore Counting Permit Pool Architecture</title>
  <desc id="desc">Visual diagram of a counting semaphore holding 3 available permits. Active threads 1, 2, and 3 hold permits, while threads 4 and 5 wait in queue until permits are released.</desc>
__COMMON_DEFS__
  <!-- Background -->
  <rect width="960" height="420" fill="var(--diagram-bg)" rx="12" />

  <!-- Main Container -->
  <g transform="translate(30, 20)">
    <rect width="900" height="380" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />

    <!-- Header -->
    <text x="24" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-text)">Concept 05: Semaphores &amp; Bounded Concurrency</text>
    <text x="24" y="50" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-muted)">A semaphore regulates access to a finite set of resources via permits. Think of a parking garage with limited slots.</text>

    <!-- Central Semaphore Box -->
    <g transform="translate(350, 68)">
      <rect width="200" height="58" rx="8" fill="#0f172a" stroke="var(--diagram-accent)" stroke-width="2" />
      <text x="100" y="22" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="600" fill="#93c5fd">Counting Semaphore</text>
      <text x="100" y="44" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="17" font-weight="800" fill="#ffffff">3 Permits Total</text>
    </g>

    <!-- Arrows from Semaphore to Active Threads -->
    <line x1="390" y1="126" x2="130" y2="182" stroke="var(--diagram-success)" stroke-width="1.8" marker-end="url(#arrow-success)" />
    <line x1="450" y1="126" x2="295" y2="182" stroke="var(--diagram-success)" stroke-width="1.8" marker-end="url(#arrow-success)" />
    <line x1="510" y1="126" x2="460" y2="182" stroke="var(--diagram-success)" stroke-width="1.8" marker-end="url(#arrow-success)" />

    <!-- Dashed arrows to Waiting Threads -->
    <line x1="535" y1="126" x2="625" y2="182" stroke="var(--diagram-line)" stroke-width="1.5" stroke-dasharray="3 3" marker-end="url(#arrow)" />
    <line x1="545" y1="122" x2="790" y2="182" stroke="var(--diagram-line)" stroke-width="1.5" stroke-dasharray="3 3" marker-end="url(#arrow)" />

    <!-- Active Threads (Has Permit) -->
    <g transform="translate(50, 190)">
      <!-- Thread 1 -->
      <rect x="0" y="0" width="150" height="50" rx="6" fill="#0f172a" stroke="var(--diagram-success)" stroke-width="1.5" />
      <text x="75" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="#ffffff">Thread 1</text>
      <text x="75" y="39" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-success)">Permit Acquired</text>

      <!-- Thread 2 -->
      <rect x="165" y="0" width="150" height="50" rx="6" fill="#0f172a" stroke="var(--diagram-success)" stroke-width="1.5" />
      <text x="240" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="#ffffff">Thread 2</text>
      <text x="240" y="39" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-success)">Permit Acquired</text>

      <!-- Thread 3 -->
      <rect x="330" y="0" width="150" height="50" rx="6" fill="#0f172a" stroke="var(--diagram-success)" stroke-width="1.5" />
      <text x="405" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="#ffffff">Thread 3</text>
      <text x="405" y="39" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-success)">Permit Acquired</text>
    </g>

    <!-- Queued Threads (Waiting for permit) -->
    <g transform="translate(545, 190)">
      <!-- Thread 4 -->
      <rect x="0" y="0" width="150" height="50" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1.5" stroke-dasharray="4 4" />
      <text x="75" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="600" fill="var(--diagram-muted)">Thread 4</text>
      <text x="75" y="39" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-warning)">Waiting (0 permits)</text>

      <!-- Thread 5 -->
      <rect x="165" y="0" width="150" height="50" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1.5" stroke-dasharray="4 4" />
      <text x="240" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="600" fill="var(--diagram-muted)">Thread 5</text>
      <text x="240" y="39" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-warning)">Waiting (0 permits)</text>
    </g>

    <!-- Return Arc (curves down to y=270, well clear of text below) -->
    <path d="M 125 240 C 125 272 770 272 770 240" fill="none" stroke="var(--diagram-accent)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#arrow-accent)" />
    
    <!-- Explanatory Label (Placed at y=298, 26px below the lowest point of the arc) -->
    <text x="450" y="298" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="600" fill="var(--diagram-accent)">When Thread 1 releases its permit, Thread 4 immediately unblocks</text>

    <!-- Footer Note (Placed at y=324, 26px below the label) -->
    <g transform="translate(50, 322)">
      <rect width="800" height="38" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="400" y="24" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="var(--diagram-muted)">
        Primary Use Cases: Database connection pool limits, outbound external API rate limiting, and resource throttling.
      </text>
    </g>
  </g>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def generate_cas_atomic():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 420" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">Compare-And-Swap (CAS) and Hardware Atomic Operations</title>
  <desc id="desc">Three-step state machine of Compare-And-Swap showing Read, Compute, and Atomic compare step with branch on match versus contention retry loop.</desc>
__COMMON_DEFS__
  <!-- Background -->
  <rect width="960" height="420" fill="var(--diagram-bg)" rx="12" />

  <!-- Left: CAS Process Flow -->
  <g transform="translate(30, 20)">
    <rect width="520" height="380" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    <text x="24" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-text)">How Compare-And-Swap (CAS) Works</text>
    <text x="24" y="50" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-muted)">Single uninterruptible CPU instruction (e.g. CMPXCHG). Zero locks needed.</text>

    <!-- Step 1 -->
    <g transform="translate(24, 66)">
      <rect width="472" height="42" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="18" y="18" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="var(--diagram-accent)">Step 1: Read &amp; Remember State</text>
      <text x="18" y="33" font-family="ui-monospace, monospace" font-size="11" fill="var(--diagram-text)">Thread reads memory location. Remembers expected_value = 5.</text>
    </g>

    <!-- Arrow 1 to 2 -->
    <line x1="260" y1="108" x2="260" y2="120" stroke="var(--diagram-line)" stroke-width="1.5" marker-end="url(#arrow)" />

    <!-- Step 2 -->
    <g transform="translate(24, 122)">
      <rect width="472" height="42" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="18" y="18" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="var(--diagram-accent)">Step 2: Local Computation</text>
      <text x="18" y="33" font-family="ui-monospace, monospace" font-size="11" fill="var(--diagram-text)">Thread computes new_value = 5 + 1 = 6 (in thread register).</text>
    </g>

    <!-- Arrow 2 to 3 -->
    <line x1="260" y1="164" x2="260" y2="176" stroke="var(--diagram-line)" stroke-width="1.5" marker-end="url(#arrow)" />

    <!-- Step 3: Atomic CAS (Height expanded to 64px, text cleanly wrapped in 2 lines) -->
    <g transform="translate(24, 178)">
      <rect width="472" height="64" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-purple)" stroke-width="1.5" />
      <text x="18" y="20" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="var(--diagram-purple)">Step 3: Atomic Compare-And-Swap (Hardware Instruction)</text>
      <text x="18" y="38" font-family="ui-monospace, monospace" font-size="10.5" fill="var(--diagram-text)">
        <tspan x="18" dy="0">if (*addr == expected) { *addr = 6; return TRUE; }</tspan>
        <tspan x="18" dy="16">else { return FALSE; /* conflict detected, retry */ }</tspan>
      </text>
    </g>

    <!-- Branch Arrows -->
    <path d="M 140 242 L 140 268" fill="none" stroke="var(--diagram-success)" stroke-width="1.5" marker-end="url(#arrow-success)" />
    <path d="M 380 242 L 380 268" fill="none" stroke="var(--diagram-warning)" stroke-width="1.5" stroke-dasharray="3 3" marker-end="url(#arrow)" />

    <!-- Branch Outcomes -->
    <g transform="translate(24, 270)">
      <!-- Success Box -->
      <rect x="16" y="0" width="200" height="50" rx="6" fill="#0f172a" stroke="var(--diagram-success)" stroke-width="1.5" />
      <text x="116" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="var(--diagram-success)">Match Found (*addr == 5)</text>
      <text x="116" y="39" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="#ffffff">Atomic Write Succeeds</text>

      <!-- Failure Box -->
      <rect x="256" y="0" width="200" height="50" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1.5" />
      <text x="356" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="var(--diagram-warning)">Mismatch (*addr != 5)</text>
      <text x="356" y="39" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="var(--diagram-text)">Retry Loop from Step 1</text>
    </g>

    <!-- Retry Loop Arc -->
    <path d="M 456 295 C 510 295 510 88 496 88" fill="none" stroke="var(--diagram-line)" stroke-width="1.2" stroke-dasharray="3 3" marker-end="url(#arrow)" />
  </g>

  <!-- Right: Why It Matters & Real World Use -->
  <g transform="translate(570, 20)">
    <!-- Why It Matters -->
    <rect width="360" height="182" rx="10" fill="#0f172a" />
    <g transform="translate(24, 22)">
      <text x="0" y="16" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="600" fill="#94a3b8">Why It Matters</text>
      <text x="0" y="42" font-family="system-ui, -apple-system, sans-serif" font-size="17" font-weight="800" fill="#ffffff">No lock needed.</text>
      <text x="0" y="66" font-family="system-ui, -apple-system, sans-serif" font-size="17" font-weight="800" fill="#ffffff">No thread blocking.</text>
      <text x="0" y="96" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="#cbd5e1">
        <tspan x="0" dy="0">Avoids expensive operating system thread context</tspan>
        <tspan x="0" dy="16">switches. Threads spin in userspace instead of</tspan>
        <tspan x="0" dy="16">blocking the kernel scheduler.</tspan>
      </text>
    </g>

    <!-- Real-World Implementations -->
    <g transform="translate(0, 198)">
      <rect width="360" height="182" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
      <g transform="translate(24, 22)">
        <text x="0" y="14" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="var(--diagram-accent)">Real-World Production Uses</text>
        <g transform="translate(0, 26)">
          <text x="0" y="14" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="var(--diagram-text)">• Java AtomicInteger / AtomicReference</text>
          <text x="0" y="30" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-muted)">CPU CMPXCHG hardware lock prefix</text>

          <text x="0" y="54" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="var(--diagram-text)">• Redis WATCH / MULTI / EXEC</text>
          <text x="0" y="70" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-muted)">Key version check before transaction commit</text>

          <text x="0" y="94" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="var(--diagram-text)">• Database Optimistic Version Columns</text>
          <text x="0" y="110" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-muted)">UPDATE tbl SET v=v+1 WHERE id=1 AND v=current</text>
        </g>
      </g>
    </g>
  </g>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def generate_thread_pool_vs_event_loop():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 420" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">Thread Pools vs Event Loops Concurrency Runtimes</title>
  <desc id="desc">Architectural comparison of a pre-allocated Worker Thread Pool consuming from a queue versus a Single-Threaded Asynchronous Event Loop using non-blocking I/O multiplexing.</desc>
__COMMON_DEFS__
  <!-- Background -->
  <rect width="960" height="420" fill="var(--diagram-bg)" rx="12" />

  <!-- Left Card: Thread Pool -->
  <g transform="translate(30, 20)">
    <rect width="435" height="380" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    
    <!-- Header -->
    <rect x="0" y="0" width="435" height="50" rx="10" fill="var(--diagram-accent-bg)" />
    <path d="M 0 38 L 0 50 L 435 50 L 435 38 Z" fill="var(--diagram-accent-bg)" />
    <text x="20" y="31" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-accent)">Worker Thread Pool</text>

    <!-- Description -->
    <text x="20" y="74" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-text)">
      <tspan x="20" dy="0">Spawning new threads per request is too expensive.</tspan>
      <tspan x="20" dy="17">Tasks wait in a queue and are dispatched to a pre-allocated,</tspan>
      <tspan x="20" dy="17">fixed pool of worker threads. No per-request spin-up cost.</tspan>
    </text>

    <!-- Visual Diagram: Queue to Workers -->
    <g transform="translate(20, 135)">
      <!-- Task Queue -->
      <g transform="translate(0, 0)">
        <rect width="130" height="145" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1.5" />
        <text x="65" y="20" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="var(--diagram-text)">Task Queue</text>

        <!-- Tasks inside Queue -->
        <rect x="15" y="32" width="100" height="26" rx="4" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1" />
        <text x="65" y="49" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="var(--diagram-text)">Task 1</text>

        <rect x="15" y="66" width="100" height="26" rx="4" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1" />
        <text x="65" y="83" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="var(--diagram-text)">Task 2</text>

        <rect x="15" y="100" width="100" height="26" rx="4" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1" />
        <text x="65" y="117" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" fill="var(--diagram-text)">Task 3</text>
      </g>

      <!-- Dispatch Arrows -->
      <line x1="130" y1="45" x2="238.2" y2="27" stroke="var(--diagram-line)" stroke-width="1.5" marker-end="url(#arrow)" />
      <line x1="130" y1="79" x2="238.2" y2="71" stroke="var(--diagram-line)" stroke-width="1.5" marker-end="url(#arrow)" />
      <line x1="130" y1="113" x2="238.2" y2="115" stroke="var(--diagram-line)" stroke-width="1.5" marker-end="url(#arrow)" />

      <!-- Worker Threads -->
      <g transform="translate(240, 10)">
        <rect x="0" y="0" width="150" height="34" rx="6" fill="#0f172a" />
        <text x="75" y="21" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="#ffffff">Worker Thread 1</text>

        <rect x="0" y="44" width="150" height="34" rx="6" fill="#1e293b" />
        <text x="75" y="65" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="#ffffff">Worker Thread 2</text>

        <rect x="0" y="88" width="150" height="34" rx="6" fill="#334155" />
        <text x="75" y="109" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="#ffffff">Worker Thread 3</text>
      </g>
    </g>

    <!-- Footer Note -->
    <g transform="translate(20, 295)">
      <rect width="395" height="68" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="16" y="20" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="var(--diagram-accent)">Best Fit &amp; Production Examples:</text>
      <text x="16" y="38" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-text)">
        <tspan x="16" dy="0">• CPU-intensive tasks and blocking file/DB I/O.</tspan>
        <tspan x="16" dy="16" fill="var(--diagram-muted)">• Java ThreadPoolExecutor, Python concurrent.futures.</tspan>
      </text>
    </g>
  </g>

  <!-- Right Card: Event Loop -->
  <g transform="translate(495, 20)">
    <rect width="435" height="380" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    
    <!-- Header -->
    <rect x="0" y="0" width="435" height="50" rx="10" fill="var(--diagram-purple-bg)" />
    <path d="M 0 38 L 0 50 L 435 50 L 435 38 Z" fill="var(--diagram-purple-bg)" />
    <text x="20" y="31" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-purple)">Asynchronous Event Loop</text>

    <!-- Description -->
    <text x="20" y="74" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-text)">
      <tspan x="20" dy="0">A single main thread multiplexes thousands of connections.</tspan>
      <tspan x="20" dy="17">While waiting for I/O (network/disk), the thread switches to</tspan>
      <tspan x="20" dy="17">other events and fires callbacks when data is ready.</tspan>
    </text>

    <!-- Visual Diagram: Circular Event Loop -->
    <g transform="translate(142.5, 135)">
      <!-- Outer circle ring -->
      <circle cx="75" cy="75" r="62" fill="none" stroke="var(--diagram-line)" stroke-width="2" stroke-dasharray="6 4" class="animated-flow" />
      
      <!-- Central Single Thread -->
      <circle cx="75" cy="75" r="30" fill="#0f172a" stroke="var(--diagram-purple)" stroke-width="2" />
      <text x="75" y="71" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">Single</text>
      <text x="75" y="85" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">Thread</text>

      <!-- Stage Markers on Ring -->
      <!-- Top: Request In -->
      <rect x="30" y="-12" width="90" height="24" rx="4" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="75" y="4" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="600" fill="var(--diagram-text)">1. Request In</text>

      <!-- Right: Wait I/O (Non-blocking) -->
      <rect x="135" y="63" width="90" height="24" rx="4" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="180" y="79" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="600" fill="var(--diagram-text)">2. Non-block I/O</text>

      <!-- Bottom: Callback Runs -->
      <rect x="30" y="138" width="90" height="24" rx="4" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="75" y="154" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="600" fill="var(--diagram-text)">3. Callback</text>

      <!-- Left: Next Task -->
      <rect x="-75" y="63" width="85" height="24" rx="4" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="-32.5" y="79" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="600" fill="var(--diagram-text)">4. Next Task</text>
    </g>

    <!-- Footer Note -->
    <g transform="translate(20, 295)">
      <rect width="395" height="68" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="16" y="20" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="var(--diagram-purple)">Best Fit &amp; Production Examples:</text>
      <text x="16" y="38" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-text)">
        <tspan x="16" dy="0">• High-concurrency I/O, WebSockets, streaming APIs.</tspan>
        <tspan x="16" dy="16" fill="var(--diagram-muted)">• Node.js, Python asyncio, Nginx, Netty event loops.</tspan>
      </text>
    </g>
  </g>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def generate_process_thread_async_models():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 500" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">Process, Thread, and Async Execution Models</title>
  <desc id="desc">Three execution models compared by their boundaries: processes have separate address spaces and communicate through IPC, threads share a process address space while keeping private stacks, and async tasks yield on nonblocking I/O so an event loop can run other tasks.</desc>
__COMMON_DEFS__
  <style>
    :root[data-theme="light"], svg[data-theme="light"], [data-theme="light"] svg {
      --diagram-bg: #f8fafc;
      --diagram-surface: #ffffff;
      --diagram-surface-subtle: #f1f5f9;
      --diagram-text: #0f172a;
      --diagram-muted: #526176;
      --diagram-border: #cbd5e1;
      --diagram-line: #64748b;
      --diagram-accent: #0f6cbd;
      --diagram-accent-bg: #eff6ff;
      --diagram-accent-border: #bfdbfe;
      --diagram-success: #059669;
      --diagram-success-bg: #ecfdf5;
      --diagram-success-border: #6ee7b7;
      --diagram-warning: #b45309;
      --diagram-warning-bg: #fffbeb;
      --diagram-warning-border: #fcd34d;
    }
    svg { font-family: system-ui, -apple-system, sans-serif; }
  </style>

  <rect width="960" height="500" rx="12" fill="var(--diagram-bg)" />
  <text x="24" y="39" font-size="12" font-weight="700" letter-spacing="1" fill="var(--diagram-accent)">CONCURRENCY MODEL FOUNDATIONS</text>
  <text x="24" y="70" font-size="26" font-weight="800" fill="var(--diagram-text)">Process, Thread, and Async Execution</text>
  <text x="24" y="91" font-size="11" fill="var(--diagram-muted)">Different ownership and scheduling models that can work together in one service.</text>

  <!-- Process: separate address spaces with explicit communication -->
  <g transform="translate(24, 106)">
    <rect width="292" height="312" rx="12" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    <path d="M 12 0 H 280 Q 292 0 292 12 V 48 H 0 V 12 Q 0 0 12 0 Z" fill="var(--diagram-accent-bg)" />
    <text x="18" y="30" font-size="16" font-weight="750" fill="var(--diagram-accent)">Process</text>

    <rect x="20" y="66" width="100" height="104" rx="8" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-accent-border)" stroke-width="1.3" />
    <text x="70" y="85" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--diagram-text)">Process A</text>
    <rect x="29" y="96" width="82" height="46" rx="6" fill="var(--diagram-accent-bg)" stroke="var(--diagram-accent-border)" stroke-width="1" />
    <text x="70" y="115" text-anchor="middle" font-size="9.3" fill="var(--diagram-accent)">Private</text>
    <text x="70" y="129" text-anchor="middle" font-size="9.3" fill="var(--diagram-accent)">address space</text>
    <text x="70" y="158" text-anchor="middle" font-size="8.8" fill="var(--diagram-muted)">own resources</text>

    <rect x="172" y="66" width="100" height="104" rx="8" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-accent-border)" stroke-width="1.3" />
    <text x="222" y="85" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--diagram-text)">Process B</text>
    <rect x="181" y="96" width="82" height="46" rx="6" fill="var(--diagram-accent-bg)" stroke="var(--diagram-accent-border)" stroke-width="1" />
    <text x="222" y="115" text-anchor="middle" font-size="9.3" fill="var(--diagram-accent)">Private</text>
    <text x="222" y="129" text-anchor="middle" font-size="9.3" fill="var(--diagram-accent)">address space</text>
    <text x="222" y="158" text-anchor="middle" font-size="8.8" fill="var(--diagram-muted)">own resources</text>
    <line x1="122" y1="133" x2="170" y2="133" stroke="var(--diagram-accent)" stroke-width="1.5" marker-start="url(#arrow-accent)" marker-end="url(#arrow-accent)" />
    <text x="146" y="119" text-anchor="middle" font-size="8.8" font-weight="700" fill="var(--diagram-accent)">IPC</text>

    <text x="16" y="201" font-size="10.2" fill="var(--diagram-text)">
      <tspan x="16" dy="0">Separate address spaces provide isolation.</tspan>
      <tspan x="16" dy="15">The OS schedules each process's threads.</tspan>
      <tspan x="16" dy="15">Coordinate across processes with IPC.</tspan>
    </text>
    <rect x="16" y="270" width="260" height="28" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="146" y="288" text-anchor="middle" font-size="9.4" fill="var(--diagram-text)"><tspan font-weight="700" fill="var(--diagram-accent)">Best fit:</tspan> isolation and independent jobs</text>
  </g>

  <!-- Threads: private execution state inside shared address space -->
  <g transform="translate(334, 106)">
    <rect width="292" height="312" rx="12" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    <path d="M 12 0 H 280 Q 292 0 292 12 V 48 H 0 V 12 Q 0 0 12 0 Z" fill="var(--diagram-warning-bg)" />
    <text x="18" y="30" font-size="16" font-weight="750" fill="var(--diagram-warning)">Thread</text>

    <rect x="16" y="66" width="260" height="108" rx="8" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-warning-border)" stroke-width="1.3" />
    <text x="146" y="83" text-anchor="middle" font-size="9.8" font-weight="700" fill="var(--diagram-warning)">ONE PROCESS / SHARED ADDRESS SPACE</text>
    <rect x="26" y="92" width="72" height="42" rx="6" fill="var(--diagram-warning-bg)" stroke="var(--diagram-warning-border)" stroke-width="1" />
    <text x="62" y="108" text-anchor="middle" font-size="8.8" font-weight="700" fill="var(--diagram-text)">T1</text>
    <text x="62" y="123" text-anchor="middle" font-size="8.1" fill="var(--diagram-muted)">private stack</text>
    <rect x="110" y="92" width="72" height="42" rx="6" fill="var(--diagram-warning-bg)" stroke="var(--diagram-warning-border)" stroke-width="1" />
    <text x="146" y="108" text-anchor="middle" font-size="8.8" font-weight="700" fill="var(--diagram-text)">T2</text>
    <text x="146" y="123" text-anchor="middle" font-size="8.1" fill="var(--diagram-muted)">private stack</text>
    <rect x="194" y="92" width="72" height="42" rx="6" fill="var(--diagram-warning-bg)" stroke="var(--diagram-warning-border)" stroke-width="1" />
    <text x="230" y="108" text-anchor="middle" font-size="8.8" font-weight="700" fill="var(--diagram-text)">T3</text>
    <text x="230" y="123" text-anchor="middle" font-size="8.1" fill="var(--diagram-muted)">private stack</text>
    <rect x="26" y="143" width="240" height="22" rx="5" fill="var(--diagram-warning-bg)" stroke="var(--diagram-warning-border)" stroke-width="1" />
    <text x="146" y="158" text-anchor="middle" font-size="9.3" fill="var(--diagram-warning)">Shared heap and open resources</text>

    <text x="16" y="201" font-size="10.2" fill="var(--diagram-text)">
      <tspan x="16" dy="0">Threads share one process address space.</tspan>
      <tspan x="16" dy="15">Each keeps private stack and CPU state.</tspan>
      <tspan x="16" dy="15">Synchronize access to shared mutable data.</tspan>
    </text>
    <rect x="16" y="270" width="260" height="28" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="146" y="288" text-anchor="middle" font-size="9.4" fill="var(--diagram-text)"><tspan font-weight="700" fill="var(--diagram-warning)">Best fit:</tspan> shared memory and worker pools</text>
  </g>

  <!-- Async: a cooperative event loop lets other tasks run during nonblocking I/O -->
  <g transform="translate(644, 106)">
    <rect width="292" height="312" rx="12" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    <path d="M 12 0 H 280 Q 292 0 292 12 V 48 H 0 V 12 Q 0 0 12 0 Z" fill="var(--diagram-success-bg)" />
    <text x="18" y="30" font-size="16" font-weight="750" fill="var(--diagram-success)">Async task</text>

    <text x="146" y="78" text-anchor="middle" font-size="9.8" font-weight="700" fill="var(--diagram-success)">ONE EVENT-LOOP THREAD</text>
    <rect x="40" y="87" width="212" height="22" rx="6" fill="var(--diagram-success-bg)" stroke="var(--diagram-success-border)" stroke-width="1" />
    <text x="146" y="102" text-anchor="middle" font-size="9.5" fill="var(--diagram-text)">Task A runs</text>
    <line x1="146" y1="109" x2="146" y2="117" stroke="var(--diagram-success)" stroke-width="1.4" marker-end="url(#arrow-success)" />
    <rect x="40" y="119" width="212" height="22" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="146" y="134" text-anchor="middle" font-size="9.5" fill="var(--diagram-text)">Task A awaits nonblocking I/O</text>
    <line x1="146" y1="141" x2="146" y2="149" stroke="var(--diagram-success)" stroke-width="1.4" marker-end="url(#arrow-success)" />
    <rect x="40" y="151" width="212" height="22" rx="6" fill="var(--diagram-success-bg)" stroke="var(--diagram-success-border)" stroke-width="1" />
    <text x="146" y="166" text-anchor="middle" font-size="9.5" fill="var(--diagram-text)">Task B runs meanwhile</text>
    <line x1="146" y1="173" x2="146" y2="181" stroke="var(--diagram-success)" stroke-width="1.4" marker-end="url(#arrow-success)" />
    <rect x="40" y="183" width="212" height="22" rx="6" fill="var(--diagram-success-bg)" stroke="var(--diagram-success-border)" stroke-width="1" />
    <text x="146" y="198" text-anchor="middle" font-size="9.5" fill="var(--diagram-text)">Task A resumes when ready</text>

    <text x="16" y="229" font-size="10.2" fill="var(--diagram-text)">
      <tspan x="16" dy="0">Tasks yield so the loop can switch work.</tspan>
      <tspan x="16" dy="15">Blocking calls stall the event-loop thread.</tspan>
    </text>
    <rect x="16" y="270" width="260" height="28" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="146" y="288" text-anchor="middle" font-size="9.4" fill="var(--diagram-text)"><tspan font-weight="700" fill="var(--diagram-success)">Best fit:</tspan> many nonblocking I/O waits</text>
  </g>

  <rect x="24" y="432" width="912" height="48" rx="8" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.2" />
  <text x="44" y="452" font-size="10.5" font-weight="700" fill="var(--diagram-text)">These models can combine:</text>
  <text x="44" y="469" font-size="10.5" fill="var(--diagram-muted)">A process can contain threads; an event loop can offload blocking or CPU-heavy work to bounded worker pools.</text>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def generate_process_thread_async_models_mobile():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 1090" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">Process, Thread, and Async Models for Narrow Screens</title>
  <desc id="desc">A stacked comparison for narrow screens: isolated processes exchange messages through IPC, threads share a process address space but keep private stacks, and async tasks take turns when nonblocking I/O yields control to an event loop.</desc>
__COMMON_DEFS__
  <style>
    :root[data-theme="light"], svg[data-theme="light"], [data-theme="light"] svg {
      --diagram-bg: #f8fafc;
      --diagram-surface: #ffffff;
      --diagram-surface-subtle: #f1f5f9;
      --diagram-text: #0f172a;
      --diagram-muted: #526176;
      --diagram-border: #cbd5e1;
      --diagram-line: #64748b;
      --diagram-accent: #0f6cbd;
      --diagram-accent-bg: #eff6ff;
      --diagram-accent-border: #bfdbfe;
      --diagram-success: #059669;
      --diagram-success-bg: #ecfdf5;
      --diagram-success-border: #6ee7b7;
      --diagram-warning: #b45309;
      --diagram-warning-bg: #fffbeb;
      --diagram-warning-border: #fcd34d;
    }
    svg { font-family: system-ui, -apple-system, sans-serif; }
  </style>

  <rect width="720" height="1090" rx="12" fill="var(--diagram-bg)" />
  <text x="24" y="42" font-size="15" font-weight="700" letter-spacing="1" fill="var(--diagram-accent)">CONCURRENCY MODEL FOUNDATIONS</text>
  <text x="24" y="78" font-size="29" font-weight="800" fill="var(--diagram-text)">Three Execution Models</text>
  <text x="24" y="105" font-size="16" fill="var(--diagram-muted)">Different ownership and scheduling boundaries; often combined.</text>

  <!-- Process -->
  <g transform="translate(24, 126)">
    <rect width="672" height="248" rx="14" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    <path d="M 14 0 H 658 Q 672 0 672 14 V 52 H 0 V 14 Q 0 0 14 0 Z" fill="var(--diagram-accent-bg)" />
    <text x="24" y="35" font-size="24" font-weight="750" fill="var(--diagram-accent)">Process</text>
    <rect x="48" y="74" width="228" height="92" rx="10" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-accent-border)" stroke-width="1.4" />
    <text x="162" y="105" text-anchor="middle" font-size="20" font-weight="700" fill="var(--diagram-text)">Process A</text>
    <text x="162" y="138" text-anchor="middle" font-size="16" fill="var(--diagram-accent)">Private address space</text>
    <rect x="396" y="74" width="228" height="92" rx="10" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-accent-border)" stroke-width="1.4" />
    <text x="510" y="105" text-anchor="middle" font-size="20" font-weight="700" fill="var(--diagram-text)">Process B</text>
    <text x="510" y="138" text-anchor="middle" font-size="16" fill="var(--diagram-accent)">Private address space</text>
    <line x1="280" y1="120" x2="392" y2="120" stroke="var(--diagram-accent)" stroke-width="2" marker-start="url(#arrow-accent)" marker-end="url(#arrow-accent)" />
    <text x="336" y="99" text-anchor="middle" font-size="15" font-weight="700" fill="var(--diagram-accent)">IPC</text>
    <text x="32" y="205" font-size="16" fill="var(--diagram-text)">Separate memory isolates; use IPC to coordinate.</text>
    <text x="32" y="232" font-size="16" font-weight="650" fill="var(--diagram-accent)">Best fit: independent work or stronger fault isolation</text>
  </g>

  <!-- Thread -->
  <g transform="translate(24, 392)">
    <rect width="672" height="248" rx="14" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    <path d="M 14 0 H 658 Q 672 0 672 14 V 52 H 0 V 14 Q 0 0 14 0 Z" fill="var(--diagram-warning-bg)" />
    <text x="24" y="35" font-size="24" font-weight="750" fill="var(--diagram-warning)">Thread</text>
    <rect x="32" y="70" width="608" height="111" rx="10" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-warning-border)" stroke-width="1.4" />
    <text x="336" y="94" text-anchor="middle" font-size="16" font-weight="700" fill="var(--diagram-warning)">ONE PROCESS / SHARED ADDRESS SPACE</text>
    <rect x="54" y="106" width="156" height="42" rx="7" fill="var(--diagram-warning-bg)" stroke="var(--diagram-warning-border)" />
    <text x="132" y="124" text-anchor="middle" font-size="15" font-weight="700" fill="var(--diagram-text)">T1</text>
    <text x="132" y="141" text-anchor="middle" font-size="14" fill="var(--diagram-muted)">private stack</text>
    <rect x="258" y="106" width="156" height="42" rx="7" fill="var(--diagram-warning-bg)" stroke="var(--diagram-warning-border)" />
    <text x="336" y="124" text-anchor="middle" font-size="15" font-weight="700" fill="var(--diagram-text)">T2</text>
    <text x="336" y="141" text-anchor="middle" font-size="14" fill="var(--diagram-muted)">private stack</text>
    <rect x="462" y="106" width="156" height="42" rx="7" fill="var(--diagram-warning-bg)" stroke="var(--diagram-warning-border)" />
    <text x="540" y="124" text-anchor="middle" font-size="15" font-weight="700" fill="var(--diagram-text)">T3</text>
    <text x="540" y="141" text-anchor="middle" font-size="14" fill="var(--diagram-muted)">private stack</text>
    <rect x="54" y="155" width="564" height="20" rx="5" fill="var(--diagram-warning-bg)" stroke="var(--diagram-warning-border)" />
    <text x="336" y="170" text-anchor="middle" font-size="14" fill="var(--diagram-warning)">Shared heap and open resources</text>
    <text x="32" y="210" font-size="16" fill="var(--diagram-text)">Shared memory is efficient; synchronize access to mutable state.</text>
    <text x="32" y="235" font-size="16" font-weight="650" fill="var(--diagram-warning)">Best fit: shared in-process work or bounded worker pools</text>
  </g>

  <!-- Async tasks -->
  <g transform="translate(24, 658)">
    <rect width="672" height="248" rx="14" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    <path d="M 14 0 H 658 Q 672 0 672 14 V 52 H 0 V 14 Q 0 0 14 0 Z" fill="var(--diagram-success-bg)" />
    <text x="24" y="35" font-size="24" font-weight="750" fill="var(--diagram-success)">Async task</text>
    <text x="336" y="78" text-anchor="middle" font-size="16" font-weight="700" fill="var(--diagram-success)">ONE EVENT-LOOP THREAD</text>
    <rect x="38" y="94" width="176" height="56" rx="9" fill="var(--diagram-success-bg)" stroke="var(--diagram-success-border)" stroke-width="1.3" />
    <text x="126" y="118" text-anchor="middle" font-size="16" font-weight="700" fill="var(--diagram-text)">Task A runs</text>
    <text x="126" y="139" text-anchor="middle" font-size="14" fill="var(--diagram-muted)">active</text>
    <line x1="216" y1="122" x2="250" y2="122" stroke="var(--diagram-success)" stroke-width="2" marker-end="url(#arrow-success)" />
    <rect x="254" y="94" width="176" height="56" rx="9" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1.3" />
    <text x="342" y="118" text-anchor="middle" font-size="16" font-weight="700" fill="var(--diagram-text)">Task A awaits</text>
    <text x="342" y="139" text-anchor="middle" font-size="14" fill="var(--diagram-muted)">nonblocking I/O</text>
    <line x1="432" y1="122" x2="466" y2="122" stroke="var(--diagram-success)" stroke-width="2" marker-end="url(#arrow-success)" />
    <rect x="470" y="94" width="164" height="56" rx="9" fill="var(--diagram-success-bg)" stroke="var(--diagram-success-border)" stroke-width="1.3" />
    <text x="552" y="118" text-anchor="middle" font-size="16" font-weight="700" fill="var(--diagram-text)">Task B runs</text>
    <text x="552" y="139" text-anchor="middle" font-size="14" fill="var(--diagram-muted)">meanwhile</text>
    <text x="32" y="185" font-size="15.5" fill="var(--diagram-text)">Task A resumes when I/O is ready; blocking calls stall the event loop.</text>
    <text x="32" y="222" font-size="16" font-weight="650" fill="var(--diagram-success)">Best fit: many operations waiting on nonblocking I/O</text>
  </g>

  <rect x="24" y="928" width="672" height="134" rx="14" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.3" />
  <text x="48" y="963" font-size="18" font-weight="750" fill="var(--diagram-text)">How they combine</text>
  <text x="48" y="994" font-size="16" fill="var(--diagram-muted)">A process can contain threads and run an event loop.</text>
  <text x="48" y="1022" font-size="16" fill="var(--diagram-muted)">Async coordinates waiting; CPU-heavy work needs suitable workers.</text>
  <text x="48" y="1048" font-size="16" fill="var(--diagram-muted)">Thread CPU parallelism depends on runtime and hardware support.</text>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def generate_producer_consumer():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 420" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">Producer-Consumer Pattern and Decoupled Buffer Architecture</title>
  <desc id="desc">Architectural diagram showing multiple producers publishing tasks into a bounded shared queue buffer, which absorbs load bursts while consumers process tasks at a decoupled steady rate.</desc>
__COMMON_DEFS__
  <!-- Background -->
  <rect width="960" height="420" fill="var(--diagram-bg)" rx="12" />

  <!-- Main Container -->
  <g transform="translate(30, 20)">
    <rect width="900" height="380" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />

    <!-- Header -->
    <text x="24" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-text)">Concept 08: Producer-Consumer Pattern</text>
    <text x="24" y="50" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-muted)">Producers create tasks and push them to a shared buffer. Consumers pull at their own pace. Neither waits directly for the other.</text>

    <!-- Producers Column (Left) -->
    <g transform="translate(40, 78)">
      <text x="90" y="16" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="var(--diagram-text)">Producers (Burst Speed)</text>
      
      <!-- Producer 1 -->
      <g transform="translate(0, 28)">
        <rect width="180" height="40" rx="6" fill="#0f172a" />
        <text x="90" y="19" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">Producer 1</text>
        <text x="90" y="32" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#94a3b8">Web Ingestion API</text>
      </g>

      <!-- Producer 2 -->
      <g transform="translate(0, 76)">
        <rect width="180" height="40" rx="6" fill="#0f172a" />
        <text x="90" y="19" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">Producer 2</text>
        <text x="90" y="32" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#94a3b8">Cron Scheduled Job</text>
      </g>

      <!-- Producer 3 -->
      <g transform="translate(0, 124)">
        <rect width="180" height="40" rx="6" fill="#0f172a" />
        <text x="90" y="19" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">Producer 3</text>
        <text x="90" y="32" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#94a3b8">Webhook Listener</text>
      </g>
    </g>

    <!-- Push Arrows to Queue -->
    <path d="M 220 126 L 338.2 145" fill="none" stroke="var(--diagram-line)" stroke-width="1.5" marker-end="url(#arrow)" />
    <path d="M 220 174 L 338.2 174" fill="none" stroke="var(--diagram-line)" stroke-width="1.5" marker-end="url(#arrow)" />
    <path d="M 220 222 L 338.2 203" fill="none" stroke="var(--diagram-line)" stroke-width="1.5" marker-end="url(#arrow)" />

    <!-- Shared Queue / Buffer (Center) -->
    <g transform="translate(340, 78)">
      <rect width="220" height="186" rx="8" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-accent)" stroke-width="2" />
      <text x="110" y="24" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="var(--diagram-accent)">Shared Queue Buffer</text>
      <text x="110" y="40" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="var(--diagram-muted)">Bounded FIFO Queue (Capacity: N)</text>

      <!-- Queue Items -->
      <g transform="translate(20, 52)">
        <rect width="180" height="32" rx="4" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1" />
        <text x="90" y="20" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="600" fill="var(--diagram-text)">task-uuid-001</text>
      </g>

      <g transform="translate(20, 92)">
        <rect width="180" height="32" rx="4" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1" />
        <text x="90" y="20" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="600" fill="var(--diagram-text)">task-uuid-002</text>
      </g>

      <g transform="translate(20, 132)">
        <rect width="180" height="32" rx="4" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1" />
        <text x="90" y="20" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="600" fill="var(--diagram-text)">task-uuid-003</text>
      </g>
    </g>

    <!-- Pull Arrows from Queue to Consumers -->
    <path d="M 560 145 L 678.2 126" fill="none" stroke="var(--diagram-line)" stroke-width="1.5" marker-end="url(#arrow)" />
    <path d="M 560 174 L 678.2 174" fill="none" stroke="var(--diagram-line)" stroke-width="1.5" marker-end="url(#arrow)" />
    <path d="M 560 203 L 678.2 222" fill="none" stroke="var(--diagram-line)" stroke-width="1.5" marker-end="url(#arrow)" />

    <!-- Consumers Column (Right) -->
    <g transform="translate(680, 78)">
      <text x="90" y="16" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="var(--diagram-text)">Consumers (Steady Rate)</text>
      
      <!-- Consumer 1 -->
      <g transform="translate(0, 28)">
        <rect width="180" height="40" rx="6" fill="#334155" />
        <text x="90" y="19" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">Consumer Worker 1</text>
        <text x="90" y="32" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#cbd5e1">Image Resize Worker</text>
      </g>

      <!-- Consumer 2 -->
      <g transform="translate(0, 76)">
        <rect width="180" height="40" rx="6" fill="#334155" />
        <text x="90" y="19" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">Consumer Worker 2</text>
        <text x="90" y="32" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#cbd5e1">Email Dispatcher</text>
      </g>

      <!-- Consumer 3 -->
      <g transform="translate(0, 124)">
        <rect width="180" height="40" rx="6" fill="#334155" />
        <text x="90" y="19" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">Consumer Worker 3</text>
        <text x="90" y="32" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#cbd5e1">Report Generator</text>
      </g>
    </g>

    <!-- Bottom Decoupling Callout -->
    <g transform="translate(40, 290)">
      <rect width="820" height="68" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="24" y="22" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="var(--diagram-text)">Key Architectural Benefit: Asymmetric Throughput Decoupling</text>
      <text x="24" y="40" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="var(--diagram-muted)">
        <tspan x="24" dy="0">Producers and consumers execute at independent velocities. The bounded buffer</tspan>
        <tspan x="24" dy="16">absorbs traffic bursts and provides backpressure protection to prevent OOM crashes.</tspan>
      </text>
    </g>
  </g>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def generate_pessimistic_vs_optimistic():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 440" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">Pessimistic vs Optimistic Database Locking</title>
  <desc id="desc">Comparison diagram between Pessimistic Locking using SELECT FOR UPDATE to lock database rows immediately, and Optimistic Locking using row version columns to check for conflicts at write time.</desc>
__COMMON_DEFS__
  <!-- Background -->
  <rect width="960" height="440" fill="var(--diagram-bg)" rx="12" />

  <!-- Left Card: Pessimistic Locking -->
  <g transform="translate(30, 20)">
    <rect width="435" height="400" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    
    <!-- Header -->
    <rect x="0" y="0" width="435" height="50" rx="10" fill="var(--diagram-purple-bg)" />
    <path d="M 0 38 L 0 50 L 435 50 L 435 38 Z" fill="var(--diagram-purple-bg)" />
    <text x="20" y="31" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-purple)">Pessimistic Locking</text>
    <rect x="330" y="14" width="85" height="24" rx="12" fill="var(--diagram-surface)" stroke="var(--diagram-purple-border)" stroke-width="1" />
    <text x="372.5" y="30" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="var(--diagram-purple)">Exclusive</text>

    <!-- Description -->
    <text x="20" y="74" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-text)">
      <tspan x="20" dy="0">Assumes data conflicts are frequent and inevitable.</tspan>
      <tspan x="20" dy="17">Locks the database row immediately upon read.</tspan>
      <tspan x="20" dy="17">All other transactions must block and wait until release.</tspan>
    </text>

    <!-- SQL Code Card -->
    <g transform="translate(20, 138)">
      <rect width="395" height="145" rx="6" fill="#0f172a" />
      <text x="18" y="24" font-family="ui-monospace, monospace" font-size="11" fill="#94a3b8">-- SQL Transaction Example</text>
      <text x="18" y="46" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="#93c5fd">BEGIN TRANSACTION;</text>
      <text x="18" y="68" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="#ffffff">SELECT * FROM orders</text>
      <text x="18" y="88" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="#ffffff">WHERE id = 1</text>
      <text x="18" y="108" font-family="ui-monospace, monospace" font-size="12" font-weight="700" fill="#fcd34d">FOR UPDATE;  -- row locked immediately</text>
      <text x="18" y="128" font-family="ui-monospace, monospace" font-size="11" fill="#94a3b8">-- Concurrent queries on row 1 are BLOCKED</text>
    </g>

    <!-- Best When -->
    <g transform="translate(20, 300)">
      <rect width="395" height="78" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="16" y="20" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="var(--diagram-purple)">Best Production Use Cases:</text>
      <text x="16" y="38" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-text)">
        <tspan x="16" dy="0">• Heavy write contention where retrying work is costly.</tspan>
        <tspan x="16" dy="16">• Flash sales, ticket seat bookings, and strict stock limits.</tspan>
      </text>
    </g>
  </g>

  <!-- Right Card: Optimistic Locking -->
  <g transform="translate(495, 20)">
    <rect width="435" height="400" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    
    <!-- Header -->
    <rect x="0" y="0" width="435" height="50" rx="10" fill="var(--diagram-success-bg)" />
    <path d="M 0 38 L 0 50 L 435 50 L 435 38 Z" fill="var(--diagram-success-bg)" />
    <text x="20" y="31" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-success)">Optimistic Locking</text>
    <rect x="330" y="14" width="85" height="24" rx="12" fill="var(--diagram-surface)" stroke="var(--diagram-success-border)" stroke-width="1" />
    <text x="372.5" y="30" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="var(--diagram-success)">Non-blocking</text>

    <!-- Description -->
    <text x="20" y="74" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-text)">
      <tspan x="20" dy="0">Assumes data conflicts are rare. Reads freely without locks.</tspan>
      <tspan x="20" dy="17">Records a version number and verifies it hasn't changed at</tspan>
      <tspan x="20" dy="17">write time. If changed, the transaction aborts and retries.</tspan>
    </text>

    <!-- Step Flow -->
    <g transform="translate(20, 138)">
      <!-- Step 1: Read -->
      <rect x="0" y="0" width="395" height="32" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="14" y="21" font-family="ui-monospace, monospace" font-size="11" fill="var(--diagram-text)">1. READ: balance = 100, version = 5</text>

      <line x1="197.5" y1="32" x2="197.5" y2="42" stroke="var(--diagram-line)" stroke-width="1" marker-end="url(#arrow)" />

      <!-- Step 2: Compute -->
      <rect x="0" y="44" width="395" height="32" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="14" y="65" font-family="ui-monospace, monospace" font-size="11" fill="var(--diagram-text)">2. COMPUTE: new_balance = 100 + 50 = 150</text>

      <line x1="197.5" y1="76" x2="197.5" y2="86" stroke="var(--diagram-line)" stroke-width="1" marker-end="url(#arrow)" />

      <!-- Step 3: Conditional Update -->
      <rect x="0" y="88" width="395" height="52" rx="6" fill="#0f172a" stroke="var(--diagram-success)" stroke-width="1.5" />
      <text x="14" y="108" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="#ffffff">3. UPDATE orders SET balance=150, version=6</text>
      <text x="14" y="126" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="#6ee7b7">   WHERE id = 1 AND version = 5;</text>
    </g>

    <!-- Best When -->
    <g transform="translate(20, 300)">
      <rect width="395" height="78" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1" />
      <text x="16" y="20" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="700" fill="var(--diagram-success)">Best Production Use Cases:</text>
      <text x="16" y="38" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="var(--diagram-text)">
        <tspan x="16" dy="0">• Read-heavy systems (90%+ reads) with rare write collisions.</tspan>
        <tspan x="16" dy="16">• User profile updates, CMS, and low-contention APIs.</tspan>
      </text>
    </g>
  </g>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def generate_distributed_locks_fencing():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 495" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">Distributed Locks and Monotonic Fencing Tokens</title>
  <desc id="desc">Distributed coordination architecture showing Redis/ZooKeeper issuing monotonic fencing tokens. Server A with stale token 42 is rejected by storage, while Server B with token 43 successfully writes.</desc>
__COMMON_DEFS__
  <!-- Background -->
  <rect width="960" height="495" fill="var(--diagram-bg)" rx="12" />

  <!-- Main Container -->
  <g transform="translate(30, 20)">
    <rect width="900" height="455" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />

    <!-- Header -->
    <text x="24" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-text)">Concept 10: Distributed Locks &amp; Fencing Tokens</text>
    <text x="24" y="50" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-muted)">When multiple servers share a resource across a network, a database lock is not enough. Fencing tokens prevent stale writes after GC pauses.</text>

    <!-- Top: Distributed Lock Service -->
    <g transform="translate(330, 70)">
      <rect width="240" height="58" rx="8" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-purple)" stroke-width="2" />
      <text x="120" y="24" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="var(--diagram-text)">Lock Coordinator Service</text>
      <text x="120" y="44" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="600" fill="var(--diagram-purple)">Redis (Redlock) / ZooKeeper / etcd</text>
    </g>

    <!-- Lock Grant Arrows -->
    <!-- To Server A (Token 42) -->
    <path d="M 330 110 C 230 118 160 138 155 168" fill="none" stroke="var(--diagram-line)" stroke-width="1.5" stroke-dasharray="3 3" marker-end="url(#arrow)" />
    <rect x="115" y="124" width="180" height="22" rx="4" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1" />
    <text x="205" y="139" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10.5" font-weight="600" fill="var(--diagram-muted)">1. Grant Lock (Token = 42)</text>

    <!-- To Server B (Token 43) -->
    <path d="M 570 110 C 670 118 740 138 745 168" fill="none" stroke="var(--diagram-accent)" stroke-width="1.8" marker-end="url(#arrow-accent)" />
    <rect x="605" y="124" width="180" height="22" rx="4" fill="var(--diagram-accent-bg)" stroke="var(--diagram-accent-border)" stroke-width="1.2" />
    <text x="695" y="139" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10.5" font-weight="700" fill="var(--diagram-accent)">2. Grant Lock (Token = 43)</text>

    <!-- Servers Row -->
    <!-- Server A (Delayed / GC Paused) -->
    <g transform="translate(50, 172)">
      <rect width="210" height="82" rx="8" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-danger)" stroke-width="2" />
      <text x="105" y="23" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13.5" font-weight="700" fill="var(--diagram-text)">Server A</text>
      <rect x="20" y="31" width="170" height="24" rx="4" fill="var(--diagram-danger-bg)" stroke="var(--diagram-danger-border)" stroke-width="1.2" />
      <text x="105" y="47" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11.5" font-weight="700" fill="var(--diagram-danger)">Token = 42 (Expired)</text>
      <text x="105" y="70" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="600" fill="var(--diagram-danger)">GC Pause / Network Lag</text>
    </g>

    <!-- Server B (Active Lock Holder) -->
    <g transform="translate(640, 172)">
      <rect width="210" height="82" rx="8" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-success)" stroke-width="2" />
      <text x="105" y="23" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="13.5" font-weight="700" fill="var(--diagram-text)">Server B</text>
      <rect x="20" y="31" width="170" height="24" rx="4" fill="var(--diagram-success-bg)" stroke="var(--diagram-success-border)" stroke-width="1.2" />
      <text x="105" y="47" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11.5" font-weight="700" fill="var(--diagram-success)">Token = 43 (Active)</text>
      <text x="105" y="70" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="600" fill="var(--diagram-success)">Healthy Node Execution</text>
    </g>

    <!-- Write Paths to Shared Storage -->
    <!-- Server B write (Accepted) -->
    <path d="M 745 254 C 745 304 590 314 540 314" fill="none" stroke="var(--diagram-success)" stroke-width="2" marker-end="url(#arrow-success)" />
    <rect x="580" y="278" width="200" height="22" rx="4" fill="var(--diagram-success-bg)" stroke="var(--diagram-success-border)" stroke-width="1.2" />
    <text x="680" y="293" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10.5" font-weight="700" fill="var(--diagram-success)">Write token=43: ACCEPTED</text>

    <!-- Server A write (Rejected) -->
    <path d="M 155 254 C 155 304 310 314 360 314" fill="none" stroke="var(--diagram-danger)" stroke-width="1.8" stroke-dasharray="4 4" marker-end="url(#arrow-danger)" />
    <rect x="120" y="278" width="200" height="22" rx="4" fill="var(--diagram-danger-bg)" stroke="var(--diagram-danger-border)" stroke-width="1.2" />
    <text x="220" y="293" text-anchor="middle" font-family="ui-monospace, monospace" font-size="10.5" font-weight="700" fill="var(--diagram-danger)">Write token=42: REJECTED</text>

    <!-- Bottom: Shared Storage Target -->
    <g transform="translate(350, 286)">
      <rect width="200" height="56" rx="8" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="2" />
      <text x="100" y="23" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12.5" font-weight="700" fill="var(--diagram-text)">Shared Storage / DB</text>
      <text x="100" y="43" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="var(--diagram-success)">Highest Seen Token: 43</text>
    </g>

    <!-- Footer Explanation with Generous Inner and Outer Spacing -->
    <g transform="translate(50, 360)">
      <rect width="800" height="70" rx="8" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1.5" />
      <text x="24" y="22" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="var(--diagram-text)">Fencing Mechanism Rule:</text>
      <text x="24" y="42" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" fill="var(--diagram-text)">
        <tspan x="24" dy="0">Tokens monotonically increase (42 → 43). Storage strictly rejects any incoming write where</tspan>
        <tspan x="24" dy="17">token ≤ highest_token_seen, preventing silent data corruption from paused or delayed nodes.</tspan>
      </text>
    </g>
  </g>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def generate_idempotency_key_dedup():
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 480" role="img" aria-labelledby="title desc" preserveAspectRatio="xMidYMid meet">
  <title id="title">API Idempotency Key Deduplication Lifecycle</title>
  <desc id="desc">Comparison diagram showing how network timeouts without idempotency lead to double charges, versus using an Idempotency-Key header to safely deduplicate retries and return cached responses.</desc>
__COMMON_DEFS__
  <!-- Background -->
  <rect width="960" height="480" fill="var(--diagram-bg)" rx="12" />

  <!-- Left Card: Without Idempotency -->
  <g transform="translate(30, 20)">
    <rect width="435" height="440" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    
    <!-- Header -->
    <rect x="0" y="0" width="435" height="50" rx="10" fill="var(--diagram-danger-bg)" />
    <path d="M 0 38 L 0 50 L 435 50 L 435 38 Z" fill="var(--diagram-danger-bg)" />
    <text x="20" y="31" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-danger)">Without Idempotency</text>
    <rect x="330" y="14" width="85" height="24" rx="12" fill="var(--diagram-surface)" stroke="var(--diagram-danger-border)" stroke-width="1" />
    <text x="372.5" y="30" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="var(--diagram-danger)">Unsafe</text>

    <!-- Description -->
    <text x="20" y="74" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-text)">
      <tspan x="20" dy="0">Client retries mutation on network timeout.</tspan>
      <tspan x="20" dy="17">Server processed original request but ACK was dropped.</tspan>
      <tspan x="20" dy="17">Server executes again, resulting in duplicate side-effects.</tspan>
    </text>

    <!-- Sequence Flow -->
    <g transform="translate(20, 130)">
      <!-- Client Node -->
      <rect x="10" y="0" width="70" height="130" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1.5" />
      <text x="45" y="24" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="var(--diagram-text)">Client</text>
      <line x1="45" y1="36" x2="45" y2="120" stroke="var(--diagram-border)" stroke-width="1" stroke-dasharray="3 3" />

      <!-- Server Node -->
      <rect x="315" y="0" width="70" height="130" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1.5" />
      <text x="350" y="24" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="var(--diagram-text)">Server</text>
      <line x1="350" y1="36" x2="350" y2="120" stroke="var(--diagram-border)" stroke-width="1" stroke-dasharray="3 3" />

      <!-- Request 1: Pill & Arrow -->
      <line x1="80" y1="36" x2="313" y2="36" stroke="var(--diagram-line)" stroke-width="1.5" marker-end="url(#arrow)" />
      <rect x="98" y="10" width="200" height="24" rx="5" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.2" />
      <text x="198" y="26" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11.5" font-weight="700" fill="var(--diagram-text)">POST /charge ($99)</text>

      <!-- Timeout Drop Notice -->
      <line x1="315" y1="74" x2="80" y2="74" stroke="var(--diagram-danger)" stroke-width="1.5" stroke-dasharray="3 3" />
      <rect x="102" y="62" width="192" height="24" rx="5" fill="var(--diagram-danger-bg)" stroke="var(--diagram-danger-border)" stroke-width="1" />
      <text x="198" y="78" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="600" fill="var(--diagram-danger)">✕ Network Timeout / Drop</text>

      <!-- Retry Request: Pill & Arrow -->
      <line x1="80" y1="116" x2="313" y2="116" stroke="var(--diagram-danger)" stroke-width="1.8" marker-end="url(#arrow-danger)" />
      <rect x="90" y="90" width="216" height="24" rx="5" fill="var(--diagram-danger-bg)" stroke="var(--diagram-danger-border)" stroke-width="1.2" />
      <text x="198" y="106" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="var(--diagram-danger)">POST /charge ($99) [Retry]</text>
    </g>

    <!-- Outcome Box (Generous height & padding) -->
    <g transform="translate(20, 280)">
      <rect width="395" height="135" rx="8" fill="var(--diagram-danger-bg)" stroke="var(--diagram-danger-border)" stroke-width="1.5" />
      <text x="20" y="28" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="var(--diagram-danger)">Hazard: Double Charge Occurred!</text>
      <text x="20" y="58" font-family="ui-monospace, monospace" font-size="15" font-weight="800" fill="var(--diagram-danger)">$99 + $99 = $198 Charged</text>
      <text x="20" y="86" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" fill="var(--diagram-text)">
        <tspan x="20" dy="0">Customer billed twice, duplicate inventory deducted,</tspan>
        <tspan x="20" dy="18">and duplicate order notification emails dispatched.</tspan>
      </text>
    </g>
  </g>

  <!-- Right Card: With Idempotency Key -->
  <g transform="translate(495, 20)">
    <rect width="435" height="440" rx="10" fill="var(--diagram-surface)" stroke="var(--diagram-border)" stroke-width="1.5" />
    
    <!-- Header -->
    <rect x="0" y="0" width="435" height="50" rx="10" fill="var(--diagram-success-bg)" />
    <path d="M 0 38 L 0 50 L 435 50 L 435 38 Z" fill="var(--diagram-success-bg)" />
    <text x="20" y="31" font-family="system-ui, -apple-system, sans-serif" font-size="16" font-weight="700" fill="var(--diagram-success)">With Idempotency Key</text>
    <rect x="330" y="14" width="85" height="24" rx="12" fill="var(--diagram-surface)" stroke="var(--diagram-success-border)" stroke-width="1" />
    <text x="372.5" y="30" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="600" fill="var(--diagram-success)">Safe Retry</text>

    <!-- Description -->
    <text x="20" y="74" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="var(--diagram-text)">
      <tspan x="20" dy="0">Client attaches a unique Idempotency-Key header.</tspan>
      <tspan x="20" dy="17">Server atomically caches the key and execution response.</tspan>
      <tspan x="20" dy="17">Any retry with the same key returns the cached response.</tspan>
    </text>

    <!-- Sequence Flow -->
    <g transform="translate(20, 130)">
      <!-- Client Node -->
      <rect x="10" y="0" width="70" height="130" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1.5" />
      <text x="45" y="24" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="var(--diagram-text)">Client</text>
      <line x1="45" y1="36" x2="45" y2="120" stroke="var(--diagram-border)" stroke-width="1" stroke-dasharray="3 3" />

      <!-- Server Node -->
      <rect x="315" y="0" width="70" height="130" rx="6" fill="var(--diagram-surface-subtle)" stroke="var(--diagram-border)" stroke-width="1.5" />
      <text x="350" y="24" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="700" fill="var(--diagram-text)">Server</text>
      <line x1="350" y1="36" x2="350" y2="120" stroke="var(--diagram-border)" stroke-width="1" stroke-dasharray="3 3" />

      <!-- Request 1: Pill & Arrow -->
      <line x1="80" y1="36" x2="313" y2="36" stroke="var(--diagram-accent)" stroke-width="1.8" marker-end="url(#arrow-accent)" />
      <rect x="88" y="10" width="220" height="24" rx="5" fill="var(--diagram-accent-bg)" stroke="var(--diagram-accent-border)" stroke-width="1.2" />
      <text x="198" y="26" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="var(--diagram-accent)">key: txn-abc-001 ($99)</text>

      <!-- Timeout Drop Notice -->
      <line x1="315" y1="74" x2="80" y2="74" stroke="var(--diagram-warning)" stroke-width="1.5" stroke-dasharray="3 3" />
      <rect x="102" y="62" width="192" height="24" rx="5" fill="var(--diagram-warning-bg)" stroke="var(--diagram-warning-border)" stroke-width="1" />
      <text x="198" y="78" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="600" fill="var(--diagram-warning)">✕ Network Timeout / Drop</text>

      <!-- Retry Request: Pill & Arrow -->
      <line x1="80" y1="116" x2="313" y2="116" stroke="var(--diagram-success)" stroke-width="1.8" marker-end="url(#arrow-success)" />
      <rect x="88" y="90" width="220" height="24" rx="5" fill="var(--diagram-success-bg)" stroke="var(--diagram-success-border)" stroke-width="1.2" />
      <text x="198" y="106" text-anchor="middle" font-family="ui-monospace, monospace" font-size="11" font-weight="700" fill="var(--diagram-success)">key: txn-abc-001 (Same Key)</text>
    </g>

    <!-- Outcome Box (Generous height & padding) -->
    <g transform="translate(20, 280)">
      <rect width="395" height="135" rx="8" fill="var(--diagram-success-bg)" stroke="var(--diagram-success-border)" stroke-width="1.5" />
      <text x="20" y="28" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="700" fill="var(--diagram-success)">Result: Exactly-Once Mutation Semantics</text>
      <text x="20" y="58" font-family="ui-monospace, monospace" font-size="15" font-weight="800" fill="var(--diagram-success)">$99 Charged Once Only</text>
      <text x="20" y="86" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" fill="var(--diagram-text)">
        <tspan x="20" dy="0">Server identifies existing key in Redis cache, skips</tspan>
        <tspan x="20" dy="18">payment mutation, and replays cached 200 OK receipt.</tspan>
      </text>
    </g>
  </g>
</svg>
"""
    return svg.replace("__COMMON_DEFS__", COMMON_DEFS)

def main():
    generators = {
        "concurrency-architecture-topic-map.svg": generate_topic_map,
        "concurrency-vs-parallelism-execution-models.svg": generate_concurrency_vs_parallelism,
        "race-condition-lost-update-timeline.svg": generate_race_condition_timeline,
        "mutex-lock-and-deadlock-prevention.svg": generate_mutex_and_deadlock,
        "semaphore-permit-pool-lifecycle.svg": generate_semaphore_permit_pool,
        "compare-and-swap-atomic-state-machine.svg": generate_cas_atomic,
        "thread-pool-vs-event-loop-runtimes.svg": generate_thread_pool_vs_event_loop,
        "process-thread-async-execution-models.svg": generate_process_thread_async_models,
        "process-thread-async-execution-models-mobile.svg": generate_process_thread_async_models_mobile,
        "producer-consumer-buffer-architecture.svg": generate_producer_consumer,
        "pessimistic-vs-optimistic-locking-flow.svg": generate_pessimistic_vs_optimistic,
        "distributed-locks-and-fencing-tokens.svg": generate_distributed_locks_fencing,
        "api-idempotency-key-deduplication.svg": generate_idempotency_key_dedup,
    }

    print(f"Generating {len(generators)} SVG infographics with strict text containment...")
    for filename, gen_fn in generators.items():
        svg_content = gen_fn()
        path = ASSETS_DIR / filename
        path.write_text(svg_content.strip() + "\n", encoding="utf-8")
        try:
            ET.fromstring(svg_content)
            print(f"  ✓ {filename} (Valid XML)")
        except ET.ParseError as err:
            print(f"  ✗ {filename} XML Error: {err}")
            raise

    print("All concurrency SVG assets generated successfully.")

if __name__ == "__main__":
    main()
