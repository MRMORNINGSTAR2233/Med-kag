<!-- Clinical Dashboard Overview -->
<!DOCTYPE html>
<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Radiology Pre-Screen AI Dashboard</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script>
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    colors: {
                        "primary": "#a87ffb",
                        "background-dark": "#0e0e12",
                        "surface-dark": "#16161c",
                        "surface-highlight": "#1e1e26",
                        "accent-red": "#ff5f5f",
                        "accent-orange": "#ffb366",
                        "accent-green": "#4ade80",
                        "border-subtle": "rgba(255,255,255,0.06)",
                        "border-premium": "rgba(255,255,255,0.12)"
                    },
                    fontFamily: {
                        "sans": ["Inter", "sans-serif"],
                        "mono": ["JetBrains Mono", "monospace"]
                    }
                },
            },
        }
    </script>
<style type="text/tailwindcss">
        @layer base {
            body {
                @apply bg-background-dark text-slate-300 font-sans antialiased;
                background-image: 
                    radial-gradient(circle at 50% 0%, rgba(144, 80, 247, 0.05) 0%, transparent 50%),
                    url("https://www.transparenttextures.com/patterns/dark-matter.png");
            }
        }
        .premium-card {
            @apply bg-surface-dark border border-border-subtle rounded-xl relative overflow-hidden shadow-2xl;
            box-shadow: 0 4px 24px -1px rgba(0, 0, 0, 0.5), inset 0 1px 1px rgba(255, 255, 255, 0.05);
        }
        .layered-border {
            @apply border border-border-subtle;
            box-shadow: 0 0 0 1px rgba(255, 255, 255, 0.02), 0 0 0 4px rgba(0,0,0,0.2);
        }
        .kpi-gradient-purple { background: linear-gradient(135deg, rgba(144, 80, 247, 0.1) 0%, rgba(144, 80, 247, 0.02) 100%); }
        .kpi-gradient-red { background: linear-gradient(135deg, rgba(255, 77, 77, 0.12) 0%, rgba(255, 77, 77, 0.02) 100%); }
        .kpi-gradient-blue { background: linear-gradient(135deg, rgba(9, 132, 227, 0.1) 0%, rgba(9, 132, 227, 0.02) 100%); }
        .kpi-gradient-green { background: linear-gradient(135deg, rgba(11, 218, 111, 0.1) 0%, rgba(11, 218, 111, 0.02) 100%); }
        .terminal-bg {
            background: linear-gradient(to bottom, #111116, #0e0e12);
            font-family: 'JetBrains Mono', monospace;
        }
        .custom-scrollbar::-webkit-scrollbar { width: 4px; }
        .custom-scrollbar::-webkit-scrollbar-track { background: transparent; }
        .custom-scrollbar::-webkit-scrollbar-thumb { background: #2d2d3a; border-radius: 10px; }
        .chart-grid {
            background-image: linear-gradient(to right, rgba(255,255,255,0.03) 1px, transparent 1px),
                              linear-gradient(to bottom, rgba(255,255,255,0.03) 1px, transparent 1px);
            background-size: 40px 40px;
        }
    </style>
</head>
<body class="min-h-screen flex flex-col">
<header class="flex items-center justify-between px-8 py-3 bg-surface-dark/80 backdrop-blur-md border-b border-border-subtle sticky top-0 z-50">
<div class="flex items-center gap-10">
<div class="flex items-center gap-3">
<div class="size-9 flex items-center justify-center bg-gradient-to-br from-primary to-purple-700 rounded-lg shadow-lg shadow-primary/20">
<span class="material-symbols-outlined text-white text-[22px]">radiology</span>
</div>
<div>
<h2 class="text-white text-base font-bold tracking-tight leading-none">RadiologyOS</h2>
<span class="text-[10px] text-primary font-mono uppercase tracking-widest">Pre-Screen AI v2.4</span>
</div>
</div>
<nav class="hidden md:flex items-center gap-8">
<a class="text-white text-xs font-semibold tracking-wide uppercase border-b-2 border-primary pb-1" href="#">Overview</a>
<a class="text-slate-500 hover:text-white transition-colors text-xs font-semibold tracking-wide uppercase" href="#">Patient Queue</a>
<a class="text-slate-500 hover:text-white transition-colors text-xs font-semibold tracking-wide uppercase" href="#">Neural Insights</a>
<a class="text-slate-500 hover:text-white transition-colors text-xs font-semibold tracking-wide uppercase" href="#">Vault</a>
</nav>
</div>
<div class="flex flex-1 justify-end gap-6 items-center">
<div class="hidden lg:flex items-center w-72 h-9 rounded-full bg-background-dark/50 border border-border-subtle px-4 group focus-within:border-primary/50 transition-all">
<span class="material-symbols-outlined text-slate-500 text-[18px]">search</span>
<input class="bg-transparent border-none focus:ring-0 text-sm w-full placeholder:text-slate-600 font-sans" placeholder="Search manifest..."/>
<span class="text-[10px] text-slate-600 font-mono">⌘K</span>
</div>
<div class="flex gap-3">
<button class="size-9 flex items-center justify-center rounded-full bg-surface-highlight border border-border-subtle text-slate-400 hover:text-white transition-all">
<span class="material-symbols-outlined text-[20px]">notifications</span>
</button>
<div class="h-9 w-[1px] bg-border-subtle mx-1"></div>
<div class="bg-center bg-no-repeat bg-cover rounded-full size-9 border border-primary/40 ring-4 ring-primary/5" style='background-image: url("https://lh3.googleusercontent.com/aida-public/AB6AXuC4XUq_yYi4-Y7PcHn7C4ur755C7I3rJmnszTK3Zn3j_QFeZotADAfd65IuR3eOzXkWWeOa1jO0zjV81SK3sXoBah0jpT5H9hktRFpbM37OOj2XgAa5PWaaZQwsBewEXZLaoRXO0E6MbyyU1SEZc-x0mam_LCKtNs8jHOTysR5Hv7BEx7TNS5GfosZ9XRsrogvhr-xGJAoLj1ZBfUf0t6TaTLplUn01Cwe0VzqIid879R7KxGlOFRH8l9tiq2u3J9axqZXfyrVSBN0");'></div>
</div>
</div>
</header>
<main class="flex-1 p-8 max-w-[1600px] mx-auto w-full flex flex-col gap-8">
<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
<div class="premium-card p-5 kpi-gradient-purple group">
<div class="flex justify-between items-start mb-4">
<span class="text-[10px] font-mono font-bold text-primary uppercase tracking-widest">Reports Manifest</span>
<span class="material-symbols-outlined text-primary/40 group-hover:text-primary transition-colors text-xl">analytics</span>
</div>
<div class="flex items-end justify-between">
<div>
<h3 class="text-3xl font-mono font-medium text-white tracking-tighter">47</h3>
<p class="text-[11px] text-slate-500 mt-1">Processed <span class="text-accent-green">+12.4%</span></p>
</div>
<div class="h-8 w-16 bg-primary/10 rounded border border-primary/20 flex items-center justify-center">
<div class="flex gap-[2px] items-end h-4">
<div class="w-1 bg-primary/40 h-2"></div>
<div class="w-1 bg-primary/40 h-3"></div>
<div class="w-1 bg-primary h-4"></div>
<div class="w-1 bg-primary/60 h-2.5"></div>
</div>
</div>
</div>
</div>
<div class="premium-card p-5 kpi-gradient-red border-accent-red/20">
<div class="flex justify-between items-start mb-4">
<span class="text-[10px] font-mono font-bold text-accent-red uppercase tracking-widest">Critical Alert</span>
<div class="size-2 rounded-full bg-accent-red shadow-[0_0_12px_rgba(255,95,95,0.8)] animate-pulse"></div>
</div>
<div class="flex items-end justify-between">
<div>
<h3 class="text-3xl font-mono font-medium text-white tracking-tighter">08</h3>
<p class="text-[11px] text-slate-500 mt-1">Requiring <span class="text-accent-red font-bold">STAT</span> Review</p>
</div>
<span class="material-symbols-outlined text-accent-red text-3xl opacity-40">skull</span>
</div>
</div>
<div class="premium-card p-5 kpi-gradient-blue">
<div class="flex justify-between items-start mb-4">
<span class="text-[10px] font-mono font-bold text-blue-400 uppercase tracking-widest">Latency Avg</span>
<span class="material-symbols-outlined text-blue-400/40 text-xl">speed</span>
</div>
<div class="flex items-end justify-between">
<div>
<h3 class="text-3xl font-mono font-medium text-white tracking-tighter">23.4<span class="text-lg ml-1 text-slate-500">s</span></h3>
<p class="text-[11px] text-slate-500 mt-1">Target <span class="text-blue-400">25.0s</span></p>
</div>
<div class="text-xs font-mono text-accent-green">-1.5s</div>
</div>
</div>
<div class="premium-card p-5 kpi-gradient-green">
<div class="flex justify-between items-start mb-4">
<span class="text-[10px] font-mono font-bold text-accent-green uppercase tracking-widest">Validation Rate</span>
<span class="material-symbols-outlined text-accent-green/40 text-xl">verified</span>
</div>
<div class="flex items-end justify-between">
<div>
<h3 class="text-3xl font-mono font-medium text-white tracking-tighter">98.2<span class="text-lg ml-1 text-slate-500">%</span></h3>
<p class="text-[11px] text-slate-500 mt-1">39 Verified Today</p>
</div>
<div class="size-8 rounded-full border border-accent-green/30 flex items-center justify-center">
<div class="size-4 rounded-full border-2 border-accent-green border-t-transparent animate-spin"></div>
</div>
</div>
</div>
</div>
<div class="grid grid-cols-1 xl:grid-cols-12 gap-8">
<div class="xl:col-span-8 flex flex-col premium-card layered-border">
<div class="px-6 py-4 flex justify-between items-center border-b border-border-subtle bg-surface-highlight/30">
<div class="flex items-center gap-3">
<div class="size-2 rounded-full bg-primary/60"></div>
<h3 class="text-sm font-semibold text-white tracking-wide uppercase">Radiology Manifest</h3>
</div>
<div class="flex gap-2">
<button class="px-3 py-1.5 rounded-md bg-surface-highlight border border-border-subtle text-[11px] font-mono hover:border-primary/50 transition-all">FILTER</button>
<button class="px-3 py-1.5 rounded-md bg-primary/10 border border-primary/30 text-primary text-[11px] font-mono hover:bg-primary/20 transition-all">EXPORT</button>
</div>
</div>
<div class="overflow-x-auto">
<table class="w-full text-left border-collapse font-sans">
<thead>
<tr class="text-slate-500 text-[10px] uppercase tracking-[0.2em] border-b border-border-subtle bg-background-dark/30">
<th class="px-6 py-4 font-semibold">Sequence ID</th>
<th class="px-6 py-4 font-semibold">Modality</th>
<th class="px-6 py-4 font-semibold">Priority</th>
<th class="px-6 py-4 font-semibold">Inference Status</th>
<th class="px-6 py-4 font-semibold text-right">Processed At</th>
</tr>
</thead>
<tbody class="divide-y divide-border-subtle/50 text-sm">
<tr class="hover:bg-primary/5 transition-colors cursor-pointer group">
<td class="px-6 py-5 font-mono text-white text-xs">PAT-042-CR</td>
<td class="px-6 py-5"><span class="bg-surface-highlight px-2 py-1 rounded border border-border-subtle text-xs">CT_HEAD</span></td>
<td class="px-6 py-5">
<span class="inline-flex items-center gap-2 px-2.5 py-1 rounded text-[10px] font-bold bg-accent-red/10 text-accent-red border border-accent-red/20">
<span class="size-1 rounded-full bg-accent-red animate-pulse"></span> STAT
                                </span>
</td>
<td class="px-6 py-5">
<div class="flex items-center gap-3">
<div class="flex-1 max-w-[100px] h-1 bg-slate-800 rounded-full overflow-hidden">
<div class="h-full bg-primary w-[98%] shadow-[0_0_8px_rgba(168,127,251,0.5)]"></div>
</div>
<span class="text-xs font-mono text-slate-400">98%</span>
</div>
</td>
<td class="px-6 py-5 text-right font-mono text-xs text-slate-500">10:42:15</td>
</tr>
<tr class="hover:bg-primary/5 transition-colors cursor-pointer group">
<td class="px-6 py-5 font-mono text-white text-xs">PAT-041-XR</td>
<td class="px-6 py-5"><span class="bg-surface-highlight px-2 py-1 rounded border border-border-subtle text-xs">XRAY_CHEST</span></td>
<td class="px-6 py-5">
<span class="inline-flex items-center px-2.5 py-1 rounded text-[10px] font-bold bg-accent-orange/10 text-accent-orange border border-accent-orange/20">
                                    URGENT
                                </span>
</td>
<td class="px-6 py-5 text-slate-400 text-xs italic">Awaiting Specialist...</td>
<td class="px-6 py-5 text-right font-mono text-xs text-slate-500">10:38:02</td>
</tr>
<tr class="hover:bg-primary/5 transition-colors cursor-pointer group">
<td class="px-6 py-5 font-mono text-white text-xs">PAT-040-MR</td>
<td class="px-6 py-5"><span class="bg-surface-highlight px-2 py-1 rounded border border-border-subtle text-xs">MRI_BRAIN</span></td>
<td class="px-6 py-5">
<span class="inline-flex items-center px-2.5 py-1 rounded text-[10px] font-medium bg-slate-800 text-slate-400 border border-slate-700">
                                    ROUTINE
                                </span>
</td>
<td class="px-6 py-5">
<span class="text-accent-green text-xs font-mono flex items-center gap-1">
<span class="material-symbols-outlined text-sm">check_circle</span> COMPLETED
                                </span>
</td>
<td class="px-6 py-5 text-right font-mono text-xs text-slate-500">10:15:44</td>
</tr>
<tr class="hover:bg-primary/5 transition-colors cursor-pointer group">
<td class="px-6 py-5 font-mono text-white text-xs">PAT-039-CT</td>
<td class="px-6 py-5"><span class="bg-surface-highlight px-2 py-1 rounded border border-border-subtle text-xs">CT_ABD</span></td>
<td class="px-6 py-5">
<span class="inline-flex items-center px-2.5 py-1 rounded text-[10px] font-medium bg-slate-800 text-slate-400 border border-slate-700">
                                    ROUTINE
                                </span>
</td>
<td class="px-6 py-5">
<span class="text-accent-green text-xs font-mono flex items-center gap-1">
<span class="material-symbols-outlined text-sm">check_circle</span> COMPLETED
                                </span>
</td>
<td class="px-6 py-5 text-right font-mono text-xs text-slate-500">09:55:12</td>
</tr>
</tbody>
</table>
</div>
</div>
<div class="xl:col-span-4 flex flex-col premium-card layered-border terminal-bg min-h-[500px]">
<div class="px-5 py-3 flex justify-between items-center border-b border-white/5 bg-black/40">
<div class="flex items-center gap-2">
<span class="material-symbols-outlined text-accent-green text-sm">terminal</span>
<h3 class="text-[10px] font-mono font-bold text-slate-400 uppercase tracking-[0.2em]">Neural Agent Stream</h3>
</div>
<div class="flex gap-1">
<div class="size-2 rounded-full bg-slate-800"></div>
<div class="size-2 rounded-full bg-slate-800"></div>
<div class="size-2 rounded-full bg-slate-800"></div>
</div>
</div>
<div class="p-5 flex-1 overflow-y-auto custom-scrollbar space-y-5">
<div class="flex gap-4">
<span class="text-[10px] text-slate-600 font-mono mt-0.5">10:42:33</span>
<div class="flex-1">
<p class="text-[12px] text-blue-400/90 leading-relaxed font-mono">
<span class="text-blue-200">AGENT_01</span>: Loading voxels for <span class="text-white underline decoration-blue-500/30">PAT-042</span>...
                        </p>
<p class="text-[11px] text-slate-500 mt-1 font-mono">Run: Segmentation_v4.5 :: Region: Cranial_L</p>
</div>
</div>
<div class="flex gap-4 p-3 bg-accent-red/5 border-l-2 border-accent-red rounded-r">
<span class="text-[10px] text-accent-red/60 font-mono mt-0.5">10:41:15</span>
<div class="flex-1">
<p class="text-[12px] text-accent-red font-bold font-mono uppercase tracking-tight">CRITICAL_EXCEPTION</p>
<p class="text-[11px] text-accent-red/80 mt-1 font-mono leading-relaxed">
                            Hemorrhage signature detected in segment 7b. Confidence threshold exceeded (98.2%). Re-routing to emergency queue.
                        </p>
</div>
</div>
<div class="flex gap-4">
<span class="text-[10px] text-slate-600 font-mono mt-0.5">10:39:55</span>
<div class="flex-1 text-[12px] font-mono">
<span class="text-accent-green">AGENT_03</span>: <span class="text-slate-400">Task finished for</span> PAT-041.
                        <p class="text-[11px] text-slate-600 mt-1">Generated report checksum: 0x8F2...A3</p>
</div>
</div>
<div class="flex gap-4">
<span class="text-[10px] text-slate-600 font-mono mt-0.5">10:38:20</span>
<div class="flex-1 text-[12px] font-mono">
<span class="text-purple-400">ORCHESTRATOR</span>: <span class="text-slate-400">Assigned workflow: </span> [Pulmonary_Review]
                    </div>
</div>
<div class="flex gap-4">
<span class="text-[10px] text-slate-600 font-mono mt-0.5">10:35:10</span>
<div class="flex-1 text-[12px] font-mono text-slate-500 italic">
                        [System idle: Waiting for new manifest ingress...]
                    </div>
</div>
</div>
<div class="p-3 border-t border-white/5 bg-black/20 flex items-center gap-2">
<span class="text-primary text-xs font-mono">$</span>
<div class="h-4 w-2 bg-primary animate-pulse"></div>
</div>
</div>
</div>
<div class="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
<div class="premium-card layered-border p-6 chart-grid">
<div class="flex justify-between items-center mb-10">
<h3 class="text-sm font-semibold text-white tracking-wide uppercase">Severity Distribution</h3>
<div class="flex items-center gap-2 text-[10px] font-mono text-slate-500">
<span class="size-2 rounded-full bg-accent-green"></span> NORMAL
                    <span class="size-2 rounded-full bg-accent-orange ml-2"></span> URGENT
                    <span class="size-2 rounded-full bg-accent-red ml-2"></span> CRITICAL
                </div>
</div>
<div class="flex flex-col md:flex-row items-center justify-around gap-12">
<div class="relative size-56">
<div class="size-full rounded-full" style="background: conic-gradient(#4ade80 0% 60%, #ffb366 60% 90%, #ff5f5f 90% 100%);"></div>
<div class="absolute inset-[6px] rounded-full bg-background-dark/40 backdrop-blur-sm"></div>
<div class="absolute inset-[12px] rounded-full bg-surface-dark flex flex-col items-center justify-center shadow-inner">
<span class="text-4xl font-mono font-medium text-white">47</span>
<span class="text-[10px] text-slate-500 font-mono uppercase tracking-widest">Aggregate</span>
</div>
</div>
<div class="space-y-4 w-full max-w-[200px]">
<div class="flex justify-between items-center group">
<span class="text-xs text-slate-400 font-mono">Normal</span>
<div class="flex items-center gap-3">
<span class="text-sm font-mono text-white">28</span>
<div class="w-12 h-1 bg-slate-800 rounded-full overflow-hidden">
<div class="h-full bg-accent-green w-[60%]"></div>
</div>
</div>
</div>
<div class="flex justify-between items-center">
<span class="text-xs text-slate-400 font-mono">Urgent</span>
<div class="flex items-center gap-3">
<span class="text-sm font-mono text-white">14</span>
<div class="w-12 h-1 bg-slate-800 rounded-full overflow-hidden">
<div class="h-full bg-accent-orange w-[30%]"></div>
</div>
</div>
</div>
<div class="flex justify-between items-center">
<span class="text-xs text-slate-400 font-mono">Critical</span>
<div class="flex items-center gap-3">
<span class="text-sm font-mono text-white">05</span>
<div class="w-12 h-1 bg-slate-800 rounded-full overflow-hidden">
<div class="h-full bg-accent-red w-[10%]"></div>
</div>
</div>
</div>
</div>
</div>
</div>
<div class="premium-card layered-border p-6 chart-grid">
<div class="flex justify-between items-center mb-10">
<h3 class="text-sm font-semibold text-white tracking-wide uppercase">Traffic Analysis (24h)</h3>
<div class="flex gap-1 p-1 bg-background-dark/50 rounded-lg border border-border-subtle">
<button class="px-3 py-1 text-[10px] font-mono text-white bg-surface-highlight rounded-md shadow-sm border border-border-subtle">LIVE</button>
<button class="px-3 py-1 text-[10px] font-mono text-slate-500 hover:text-white transition-all">DAY</button>
<button class="px-3 py-1 text-[10px] font-mono text-slate-500 hover:text-white transition-all">WK</button>
</div>
</div>
<div class="h-56 w-full flex items-end gap-2 relative">
<div class="absolute inset-0 flex flex-col justify-between pointer-events-none">
<div class="border-t border-white/[0.03] w-full"></div>
<div class="border-t border-white/[0.03] w-full"></div>
<div class="border-t border-white/[0.03] w-full"></div>
<div class="border-t border-white/[0.03] w-full"></div>
</div>
<div class="flex-1 h-[20%] bg-gradient-to-t from-primary/20 to-primary/5 border-t border-primary/40 rounded-t-sm relative group">
<div class="opacity-0 group-hover:opacity-100 absolute -top-10 left-1/2 -translate-x-1/2 bg-surface-highlight border border-border-subtle p-2 rounded text-[10px] font-mono text-white whitespace-nowrap z-50">08:00 - 12 units</div>
</div>
<div class="flex-1 h-[35%] bg-gradient-to-t from-primary/20 to-primary/5 border-t border-primary/40 rounded-t-sm"></div>
<div class="flex-1 h-[55%] bg-gradient-to-t from-primary/20 to-primary/5 border-t border-primary/40 rounded-t-sm"></div>
<div class="flex-1 h-[75%] bg-gradient-to-t from-primary/20 to-primary/5 border-t border-primary/40 rounded-t-sm"></div>
<div class="flex-1 h-[95%] bg-gradient-to-t from-primary/20 to-primary/5 border-t border-primary/40 rounded-t-sm"></div>
<div class="flex-1 h-[60%] bg-gradient-to-t from-primary/20 to-primary/5 border-t border-primary/40 rounded-t-sm"></div>
<div class="flex-1 h-[40%] bg-gradient-to-t from-primary/20 to-primary/5 border-t border-primary/40 rounded-t-sm"></div>
<div class="flex-1 h-[50%] bg-gradient-to-t from-primary/20 to-primary/5 border-t border-primary/40 rounded-t-sm"></div>
<div class="flex-1 h-[30%] bg-gradient-to-t from-primary/20 to-primary/5 border-t border-primary/40 rounded-t-sm"></div>
<div class="flex-1 h-[25%] bg-gradient-to-t from-primary/20 to-primary/5 border-t border-primary/40 rounded-t-sm"></div>
<div class="flex-1 h-[15%] bg-gradient-to-t from-primary/20 to-primary/5 border-t border-primary/40 rounded-t-sm"></div>
<div class="flex-1 h-[10%] bg-gradient-to-t from-primary/20 to-primary/5 border-t border-primary/40 rounded-t-sm"></div>
</div>
<div class="flex justify-between mt-4 text-[10px] font-mono text-slate-600 tracking-widest px-2">
<span>08:00</span>
<span>12:00</span>
<span>16:00</span>
<span>20:00</span>
<span>00:00</span>
</div>
</div>
</div>
</main>

</body></html>

<!-- Radiologist Priority Queue -->
<!DOCTYPE html>
<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Precision Priority Queue</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script>
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    colors: {
                        "primary": "#6366f1",
                        "background-dark": "#0a0a0c",
                        "surface-dark": "#121215",
                        "border-dark": "#1f1f23",
                        "text-secondary": "#71717a",
                        "stat-red": "#ef4444",
                        "urgent-orange": "#f97316",
                        "routine-green": "#10b981",
                        "medical-blue": "#3b82f6"
                    },
                    fontFamily: {
                        "sans": ["Inter", "sans-serif"],
                        "mono": ["JetBrains Mono", "monospace"]
                    }
                },
            },
        }
    </script>
<style type="text/tailwindcss">
        @layer utilities {
            .frosted-glass {
                @apply bg-white/[0.03] backdrop-blur-md border border-white/[0.08];
            }
            .frosted-glass-hover {
                @apply hover:bg-white/[0.08] hover:border-white/[0.12] transition-all duration-300;
            }
            .timer-font {
                font-family: 'JetBrains Mono', monospace;
                letter-spacing: -0.02em;
            }
        }
        body {
            background-color: theme('colors.background-dark');
            color: theme('colors.white');
        }
        .scrollbar-hide::-webkit-scrollbar {
            display: none;
        }
    </style>
</head>
<body class="min-h-screen flex flex-col overflow-hidden font-sans antialiased">
<header class="border-b border-border-dark px-8 py-4 flex items-center justify-between bg-background-dark/80 backdrop-blur-xl sticky top-0 z-50">
<div class="flex items-center gap-6">
<div class="flex items-center gap-3">
<div class="size-9 flex items-center justify-center rounded-lg bg-primary/10 text-primary border border-primary/20">
<span class="material-symbols-outlined text-xl">clinical_notes</span>
</div>
<div>
<h2 class="text-white text-sm font-semibold tracking-tight uppercase">Precision Priority Queue</h2>
<p class="text-text-secondary text-[10px] uppercase tracking-[0.1em] font-medium">Multi-Agent Triage System</p>
</div>
</div>
<div class="h-8 w-px bg-border-dark hidden lg:block"></div>
<div class="hidden lg:flex items-center gap-6 text-sm">
<div class="flex items-center gap-2">
<span class="size-1.5 rounded-full bg-routine-green animate-pulse"></span>
<span class="text-text-secondary">42 Studies Pending</span>
</div>
</div>
</div>
<div class="flex items-center gap-4">
<div class="relative group hidden md:block">
<span class="material-symbols-outlined absolute left-3 top-1/2 -translate-y-1/2 text-text-secondary text-lg group-focus-within:text-white transition-colors">search</span>
<input class="bg-surface-dark/50 border border-border-dark text-xs rounded-full pl-10 pr-4 py-2 w-64 focus:outline-none focus:border-white/20 focus:ring-0 transition-all placeholder:text-text-secondary/50" placeholder="Search ID, Modality, Finding..." type="text"/>
</div>
<button class="relative size-9 flex items-center justify-center rounded-full border border-border-dark hover:bg-white/5 transition-colors">
<span class="material-symbols-outlined text-[20px] text-text-secondary">notifications</span>
<span class="absolute top-0 right-0 size-2 bg-stat-red rounded-full border-2 border-background-dark"></span>
</button>
<button class="flex items-center gap-2 pl-1 pr-3 py-1 rounded-full border border-border-dark hover:bg-white/5 transition-colors">
<div class="size-7 rounded-full bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center text-[10px] font-bold">RC</div>
<span class="text-xs font-medium text-white/90">Dr. Chen</span>
</button>
</div>
</header>
<main class="flex-1 flex flex-col overflow-hidden px-8 pt-8">
<div class="flex flex-wrap items-center justify-between gap-6 mb-8">
<div class="flex items-center gap-3">
<button class="frosted-glass frosted-glass-hover px-5 py-2 rounded-full text-xs font-medium text-white shadow-sm">
                All Tiers
            </button>
<button class="frosted-glass frosted-glass-hover px-5 py-2 rounded-full text-xs font-medium text-text-secondary flex items-center gap-2">
<span class="size-1.5 rounded-full bg-stat-red"></span>
                STAT
            </button>
<button class="frosted-glass frosted-glass-hover px-5 py-2 rounded-full text-xs font-medium text-text-secondary flex items-center gap-2">
<span class="size-1.5 rounded-full bg-urgent-orange"></span>
                Urgent
            </button>
<button class="frosted-glass frosted-glass-hover px-5 py-2 rounded-full text-xs font-medium text-text-secondary flex items-center gap-2">
<span class="size-1.5 rounded-full bg-routine-green"></span>
                Routine
            </button>
</div>
<div class="flex items-center gap-4">
<div class="relative">
<select class="appearance-none bg-surface-dark border border-border-dark rounded-lg pl-4 pr-10 py-2 text-xs text-text-secondary focus:outline-none focus:border-white/20 cursor-pointer">
<option>All Modalities</option>
<option>CT Scan</option>
<option>MRI</option>
<option>X-Ray</option>
</select>
<span class="material-symbols-outlined absolute right-3 top-1/2 -translate-y-1/2 text-text-secondary pointer-events-none text-lg">expand_more</span>
</div>
<button class="flex items-center gap-2 px-4 py-2 rounded-lg border border-border-dark hover:bg-white/5 text-xs text-text-secondary transition-colors">
<span class="material-symbols-outlined text-lg">refresh</span>
                Sync Queue
            </button>
</div>
</div>
<div class="flex-1 overflow-y-auto scrollbar-hide pb-20">
<table class="w-full border-separate border-spacing-y-4">
<thead>
<tr class="text-text-secondary text-[10px] uppercase tracking-widest font-semibold">
<th class="px-6 pb-2 text-left font-semibold">Rank</th>
<th class="px-6 pb-2 text-left font-semibold">Study ID</th>
<th class="px-6 pb-2 text-center font-semibold">Confidence</th>
<th class="px-6 pb-2 text-left font-semibold">Tier</th>
<th class="px-6 pb-2 text-left font-semibold">Modality</th>
<th class="px-6 pb-2 text-left font-semibold">Primary Clinical Finding</th>
<th class="px-6 pb-2 text-right font-semibold">In Queue</th>
<th class="px-6 pb-2 text-center font-semibold">Action</th>
</tr>
</thead>
<tbody>
<tr class="group transition-all duration-300">
<td class="bg-surface-dark border-y border-l border-border-dark rounded-l-xl px-6 py-6 text-xs text-text-secondary relative">
<div class="absolute left-0 top-4 bottom-4 w-[2px] bg-stat-red"></div>
                        #01
                    </td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6 text-sm font-medium text-white/90">P-9942</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6 text-center">
<div class="inline-block px-2 py-1 rounded bg-stat-red/10 text-stat-red text-xs font-mono font-bold border border-stat-red/20">98.4</div>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6">
<span class="text-[10px] font-bold tracking-tighter px-2 py-0.5 rounded-full border border-stat-red text-stat-red uppercase">STAT</span>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6">
<div class="flex items-center gap-2 text-xs text-white/80">
<span class="material-symbols-outlined text-lg text-primary">biotech</span>
                            CT Chest
                        </div>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6">
<div class="text-sm font-medium text-white mb-0.5">Pulmonary Embolism</div>
<div class="text-xs text-text-secondary">Right lower lobe • High priority triage</div>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6 text-right">
<div class="timer-font text-base font-medium text-stat-red">02:34</div>
</td>
<td class="bg-surface-dark border-y border-r border-border-dark rounded-r-xl px-6 py-6 text-center">
<button class="bg-primary hover:bg-indigo-400 text-white text-[11px] font-bold uppercase tracking-wider px-6 py-2 rounded-lg transition-all shadow-lg shadow-primary/10">Review</button>
</td>
</tr>
<tr class="group transition-all duration-300">
<td class="bg-surface-dark border-y border-l border-border-dark rounded-l-xl px-6 py-6 text-xs text-text-secondary relative">
<div class="absolute left-0 top-4 bottom-4 w-[2px] bg-stat-red"></div>
                        #02
                    </td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6 text-sm font-medium text-white/90">P-8821</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6 text-center">
<div class="inline-block px-2 py-1 rounded bg-stat-red/10 text-stat-red text-xs font-mono font-bold border border-stat-red/20">92.1</div>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6">
<span class="text-[10px] font-bold tracking-tighter px-2 py-0.5 rounded-full border border-stat-red text-stat-red uppercase">STAT</span>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6">
<div class="flex items-center gap-2 text-xs text-white/80">
<span class="material-symbols-outlined text-lg text-primary">psychology</span>
                            MRI Brain
                        </div>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6">
<div class="text-sm font-medium text-white mb-0.5">Acute Ischemic Stroke</div>
<div class="text-xs text-text-secondary">MCA territory • Diffusion restriction</div>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6 text-right">
<div class="timer-font text-base font-medium text-stat-red">05:12</div>
</td>
<td class="bg-surface-dark border-y border-r border-border-dark rounded-r-xl px-6 py-6 text-center">
<button class="bg-primary hover:bg-indigo-400 text-white text-[11px] font-bold uppercase tracking-wider px-6 py-2 rounded-lg transition-all">Review</button>
</td>
</tr>
<tr class="group transition-all duration-300">
<td class="bg-surface-dark border-y border-l border-border-dark rounded-l-xl px-6 py-6 text-xs text-text-secondary relative">
<div class="absolute left-0 top-4 bottom-4 w-[2px] bg-urgent-orange"></div>
                        #03
                    </td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6 text-sm font-medium text-white/90">P-7734</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6 text-center">
<div class="inline-block px-2 py-1 rounded bg-urgent-orange/10 text-urgent-orange text-xs font-mono font-bold border border-urgent-orange/20">85.0</div>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6">
<span class="text-[10px] font-bold tracking-tighter px-2 py-0.5 rounded-full border border-urgent-orange text-urgent-orange uppercase">URGENT</span>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6">
<div class="flex items-center gap-2 text-xs text-white/80">
<span class="material-symbols-outlined text-lg text-primary">imagesmode</span>
                            X-Ray Chest
                        </div>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6">
<div class="text-sm font-medium text-white mb-0.5">Pneumothorax</div>
<div class="text-xs text-text-secondary">Apical lucency detected</div>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6 text-right">
<div class="timer-font text-base font-medium text-white/60">12:45</div>
</td>
<td class="bg-surface-dark border-y border-r border-border-dark rounded-r-xl px-6 py-6 text-center">
<button class="border border-primary/40 hover:bg-primary/10 text-primary text-[11px] font-bold uppercase tracking-wider px-6 py-2 rounded-lg transition-all">Review</button>
</td>
</tr>
<tr class="group transition-all duration-300">
<td class="bg-surface-dark border-y border-l border-border-dark rounded-l-xl px-6 py-6 text-xs text-text-secondary relative">
<div class="absolute left-0 top-4 bottom-4 w-[2px] bg-routine-green"></div>
                        #04
                    </td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6 text-sm font-medium text-white/90">P-5501</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6 text-center">
<div class="inline-block px-2 py-1 rounded bg-white/5 text-text-secondary text-xs font-mono font-bold border border-white/10">65.2</div>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6">
<span class="text-[10px] font-bold tracking-tighter px-2 py-0.5 rounded-full border border-routine-green text-routine-green uppercase">ROUTINE</span>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6">
<div class="flex items-center gap-2 text-xs text-white/80">
<span class="material-symbols-outlined text-lg text-primary">skeleton</span>
                            X-Ray Limb
                        </div>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6">
<div class="text-sm font-medium text-white mb-0.5">Hairline Fracture</div>
<div class="text-xs text-text-secondary">Left tibia • Non-displaced</div>
</td>
<td class="bg-surface-dark border-y border-border-dark px-6 py-6 text-right">
<div class="timer-font text-base font-medium text-white/40">45:10</div>
</td>
<td class="bg-surface-dark border-y border-r border-border-dark rounded-r-xl px-6 py-6 text-center">
<button class="border border-primary/40 hover:bg-primary/10 text-primary text-[11px] font-bold uppercase tracking-wider px-6 py-2 rounded-lg transition-all">Review</button>
</td>
</tr>
</tbody>
</table>
</div>
<div class="fixed bottom-0 left-0 right-0 bg-background-dark/80 backdrop-blur-xl border-t border-border-dark px-8 py-4 flex items-center justify-between z-50">
<div class="flex items-center gap-8">
<div class="flex flex-col">
<span class="text-[10px] text-text-secondary uppercase tracking-widest font-semibold">Total Load</span>
<span class="text-sm font-medium text-white">42 Active Cases</span>
</div>
<div class="h-6 w-px bg-border-dark"></div>
<div class="flex flex-col">
<span class="text-[10px] text-text-secondary uppercase tracking-widest font-semibold">Avg Triage Time</span>
<span class="text-sm font-medium text-white">1.8s</span>
</div>
</div>
<div class="flex items-center gap-2">
<button class="size-8 rounded flex items-center justify-center border border-border-dark hover:bg-white/5 text-text-secondary transition-colors">
<span class="material-symbols-outlined text-lg">chevron_left</span>
</button>
<div class="flex items-center gap-1">
<button class="size-8 rounded flex items-center justify-center bg-primary/20 text-primary border border-primary/30 text-xs font-bold">1</button>
<button class="size-8 rounded flex items-center justify-center hover:bg-white/5 text-text-secondary text-xs font-bold">2</button>
<button class="size-8 rounded flex items-center justify-center hover:bg-white/5 text-text-secondary text-xs font-bold">3</button>
</div>
<button class="size-8 rounded flex items-center justify-center border border-border-dark hover:bg-white/5 text-text-secondary transition-colors">
<span class="material-symbols-outlined text-lg">chevron_right</span>
</button>
</div>
</div>
</main>
<div class="fixed right-8 bottom-24 w-80">
<div class="frosted-glass rounded-2xl p-5 shadow-2xl border border-stat-red/20">
<div class="flex items-start gap-4">
<div class="size-8 rounded-full bg-stat-red/10 flex items-center justify-center shrink-0">
<span class="material-symbols-outlined text-stat-red text-xl">priority_high</span>
</div>
<div class="flex-1">
<div class="flex items-center justify-between mb-1">
<h4 class="text-white text-xs font-bold uppercase tracking-tight">Critical Alert</h4>
<span class="timer-font text-stat-red text-xs">JUST NOW</span>
</div>
<p class="text-text-secondary text-[11px] leading-relaxed mb-4">
                    New STAT study detected: <span class="text-white font-medium">P-0021</span>. Multi-agent consensus indicates high probability of intracranial hemorrhage.
                </p>
<div class="flex gap-2">
<button class="flex-1 bg-stat-red text-white text-[10px] font-bold uppercase py-2 rounded shadow-lg shadow-stat-red/20">Intercept Now</button>
<button class="px-3 border border-white/10 hover:bg-white/5 text-text-secondary text-[10px] rounded transition-colors">Ignore</button>
</div>
</div>
</div>
</div>
</div>

</body></html>

<!DOCTYPE html>
<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>Diagnostic Analysis Suite</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&amp;family=Lora:ital,wght@0,400;0,500;1,400;1,500&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<style type="text/tailwindcss">
        :root {
            --primary: #8b5cf6;
            --secondary: #6366f1;
            --bg-deep: #0a0b14;
            --surface-blue: #161b33;
            --glass-white: rgba(255, 255, 255, 0.03);
            --glass-border: rgba(255, 255, 255, 0.08);
            --clinical-red: #f43f5e;
            --clinical-blue: #38bdf8;
        }
        .glass-panel {
            @apply backdrop-blur-xl bg-opacity-20 border border-[var(--glass-border)];
        }
        .narrative-flow-line {
            position: absolute;
            left: 27px;
            top: 0;
            bottom: 0;
            width: 2px;
            background: linear-gradient(to bottom, transparent, var(--secondary), var(--primary), transparent);
            opacity: 0.3;
        }
        .serif-report {
            font-family: 'Lora', serif;
            line-height: 1.8;
            letter-spacing: -0.01em;
        }
        .clinical-gauge-track {
            stroke: rgba(255, 255, 255, 0.05);
            stroke-dasharray: 4 2;
        }
        .clinical-gauge-fill {
            stroke: var(--clinical-red);
            filter: drop-shadow(0 0 8px rgba(244, 63, 94, 0.4));
        }
        .breathing-node {
            box-shadow: 0 0 20px rgba(139, 92, 246, 0.2);
        }
    </style>
<script id="tailwind-config">
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    colors: {
                        "primary": "#8b5cf6",
                        "secondary": "#6366f1",
                        "deep-blue": "#0a0b14",
                        "soft-purple": "#a78bfa",
                        "clinical-bg": "#111827",
                    },
                    fontFamily: {
                        "sans": ["Inter", "sans-serif"],
                        "serif": ["Lora", "serif"]
                    }
                },
            },
        }
    </script>
</head>
<body class="bg-deep-blue text-slate-200 min-h-screen flex flex-col font-sans selection:bg-primary/30">
<header class="flex items-center justify-between border-b border-white/5 bg-deep-blue/80 backdrop-blur-xl px-8 py-3 sticky top-0 z-50">
<div class="flex items-center gap-4">
<div class="size-9 flex items-center justify-center bg-gradient-to-br from-secondary/40 to-primary/40 rounded-lg border border-white/10 shadow-lg">
<span class="material-symbols-outlined text-xl text-white">neurology</span>
</div>
<div>
<h2 class="text-white text-base font-semibold leading-none tracking-tight">Diagnostic Analysis Suite</h2>
<p class="text-[9px] text-soft-purple/60 uppercase tracking-[0.2em] mt-1 font-bold">Multi-Agent Radiology AI</p>
</div>
</div>
<div class="flex items-center gap-6">
<div class="hidden md:flex items-center gap-5">
<div class="flex flex-col items-end">
<span class="text-[9px] text-slate-500 uppercase font-bold tracking-widest">System Status</span>
<span class="text-[11px] text-clinical-blue font-medium">Neural Core Active</span>
</div>
<div class="h-6 w-px bg-white/10"></div>
<div class="flex items-center gap-3">
<div class="text-right">
<p class="text-sm font-semibold text-white">Dr. Sarah Chen</p>
<p class="text-[10px] text-slate-400">Attending Radiologist</p>
</div>
<div class="bg-center bg-no-repeat aspect-square bg-cover rounded-full size-9 ring-2 ring-white/5" style='background-image: url("https://lh3.googleusercontent.com/aida-public/AB6AXuCTC-766hYIIm0UpgQ10bnJqAUkEFeL-7NlNq7ZunwjwHuOpJaz24_cBWO-cY-hQRUDp0EDV8TgR8yOmJUKM7UV-ckYc8GjOBmCn_oD_xryM1t0IOih9gcAyxHfh_2qW2Pjmt_Sk9078ECC17-9dV4R7-JYLWqITdnjaRkRFz_Vla2nTQED93eEtfrefLDBi7pZ3oLVNlQMIvlqXyEs_V0T7rDdTCqbq0sMlTYVYdvwQBm3QIHy7PA9aQWzXvDcmgwoS0Ksrf1qHuA");'></div>
</div>
</div>
</div>
</header>
<main class="flex-1 p-6 lg:p-10 max-w-[1600px] mx-auto w-full grid grid-cols-12 gap-8">
<div class="col-span-12 lg:col-span-7 space-y-6">
<div class="flex items-center gap-2 mb-4 text-[10px] font-bold uppercase tracking-widest text-slate-500">
<a class="hover:text-primary transition-colors" href="#">Inventory</a>
<span class="material-symbols-outlined text-xs">chevron_right</span>
<span class="text-white">Active Case: PAT-042</span>
</div>
<div class="glass-panel rounded-3xl p-8 flex justify-between items-center relative overflow-hidden">
<div class="absolute inset-0 bg-gradient-to-br from-secondary/5 to-transparent"></div>
<div class="relative z-10 flex gap-6 items-center">
<div class="size-14 rounded-2xl bg-white/5 border border-white/10 flex items-center justify-center text-white/80">
<span class="material-symbols-outlined text-2xl">person</span>
</div>
<div>
<h1 class="text-2xl font-bold text-white tracking-tight">James Doe <span class="text-slate-500 font-light ml-2">ID: PAT-042</span></h1>
<p class="text-slate-400 text-sm mt-1 flex items-center gap-2">
<span class="bg-white/5 px-2 py-0.5 rounded text-[10px]">54Y / M</span>
<span class="size-1 rounded-full bg-slate-600"></span>
                        CT Chest w/ Contrast (Angio Protocol)
                    </p>
</div>
</div>
<div class="text-right">
<div class="text-[10px] text-clinical-blue font-bold tracking-widest uppercase mb-1">Queue Priority</div>
<div class="text-2xl font-light text-white italic">Immediate Review</div>
</div>
</div>
<div class="relative px-2 py-4">
<h3 class="text-slate-500 text-[10px] font-bold uppercase tracking-[0.2em] mb-8 ml-2">Agent Pipeline Insight</h3>
<div class="relative space-y-12 ml-4">
<div class="narrative-flow-line"></div>
<div class="relative flex items-start gap-8 group">
<div class="z-10 size-10 rounded-full glass-panel flex items-center justify-center text-clinical-blue border-clinical-blue/30 bg-clinical-blue/10">
<span class="material-symbols-outlined text-lg">check_circle</span>
</div>
<div class="flex-1 pb-4">
<div class="flex justify-between items-center mb-1">
<h4 class="text-sm font-bold text-white">Extraction Agent</h4>
<span class="text-[10px] text-slate-500 font-mono">14:02:11</span>
</div>
<p class="text-xs text-slate-400 leading-relaxed font-light">Localized 2 primary vascular findings and correlated with previous scan from 2023-11-12. No prior embolism noted.</p>
</div>
</div>
<div class="relative flex items-start gap-8 group">
<div class="z-10 relative">
<div class="absolute inset-0 size-10 rounded-full bg-primary/30 blur-md animate-pulse"></div>
<div class="relative size-10 rounded-full glass-panel flex items-center justify-center text-white border-primary/50 bg-primary/20 breathing-node">
<span class="material-symbols-outlined text-lg animate-spin-slow" style="animation: spin 6s linear infinite;">clinical_notes</span>
</div>
</div>
<div class="flex-1 pb-4">
<div class="flex justify-between items-center mb-1">
<h4 class="text-sm font-bold text-white flex items-center gap-2">
                                Clinical Correlation Agent
                                <span class="size-1.5 rounded-full bg-primary"></span>
</h4>
<span class="text-[10px] text-primary font-bold animate-pulse">ANALYZING...</span>
</div>
<p class="text-xs text-slate-300 leading-relaxed font-light">Cross-referencing laboratory markers (D-dimer: 2400 ng/mL) with visualized pulmonary artery filling defects...</p>
<div class="mt-4 w-full h-1 bg-white/5 rounded-full overflow-hidden max-w-sm">
<div class="h-full bg-gradient-to-r from-secondary to-primary w-3/4"></div>
</div>
</div>
</div>
<div class="relative flex items-start gap-8 opacity-40">
<div class="z-10 size-10 rounded-full glass-panel flex items-center justify-center text-slate-500 border-white/10">
<span class="material-symbols-outlined text-lg">edit_note</span>
</div>
<div class="flex-1">
<h4 class="text-sm font-bold text-slate-400">Narrative Summary Generator</h4>
<p class="text-xs text-slate-500 mt-1">Pending correlation completion...</p>
</div>
</div>
</div>
</div>
</div>
<div class="col-span-12 lg:col-span-5 space-y-8">
<div class="glass-panel bg-white/[0.02] rounded-[2rem] p-8 relative overflow-hidden">
<div class="flex justify-between items-start mb-10">
<div>
<h3 class="text-white/50 font-bold uppercase tracking-[0.2em] text-[10px]">Urgency Index</h3>
<p class="text-xs text-slate-400 mt-1">Based on visual &amp; lab findings</p>
</div>
<div class="px-3 py-1 bg-clinical-red/10 border border-clinical-red/20 rounded-full text-[10px] font-black text-clinical-red tracking-widest uppercase">STAT Case</div>
</div>
<div class="relative flex justify-center py-4">
<svg class="size-56 -rotate-90 transform" viewBox="0 0 100 100">
<circle class="text-white/5" cx="50" cy="50" fill="none" r="45" stroke="currentColor" stroke-dasharray="2 1" stroke-width="0.5"></circle>
<circle class="text-white/5" cx="50" cy="50" fill="none" r="40" stroke="currentColor" stroke-width="4"></circle>
<circle class="clinical-gauge-fill" cx="50" cy="50" fill="none" r="40" stroke-dasharray="251.2" stroke-dashoffset="20" stroke-linecap="round" stroke-width="4"></circle>
<g class="opacity-20">
<line stroke="white" stroke-width="1" transform="rotate(0, 50, 50)" x1="50" x2="50" y1="5" y2="10"></line>
<line stroke="white" stroke-width="1" transform="rotate(90, 50, 50)" x1="50" x2="50" y1="5" y2="10"></line>
<line stroke="white" stroke-width="1" transform="rotate(180, 50, 50)" x1="50" x2="50" y1="5" y2="10"></line>
<line stroke="white" stroke-width="1" transform="rotate(270, 50, 50)" x1="50" x2="50" y1="5" y2="10"></line>
</g>
</svg>
<div class="absolute inset-0 flex flex-col items-center justify-center">
<span class="text-7xl font-light text-white tracking-tighter">92<span class="text-xl text-slate-500 font-medium ml-1">/100</span></span>
<span class="text-[10px] text-slate-500 font-bold uppercase tracking-widest mt-2">Critical Scale</span>
</div>
</div>
<div class="mt-8 pt-6 border-t border-white/5 text-center">
<p class="text-sm text-slate-400 leading-relaxed font-light">
                    Potential <span class="text-white font-medium">Acute Pulmonary Embolism</span> with associated <span class="text-white font-medium">RV Strain</span>. Diagnostic confidence: 94%.
                </p>
</div>
</div>
<div class="glass-panel rounded-3xl overflow-hidden bg-white/[0.01]">
<div class="px-6 py-4 border-b border-white/5 flex justify-between items-center bg-white/5">
<h3 class="text-white font-semibold text-xs flex items-center gap-2">
<span class="material-symbols-outlined text-clinical-red text-sm">emergency</span>
                    Critical Findings
                </h3>
</div>
<div class="p-4 space-y-3">
<div class="glass-panel bg-white/[0.04] border-clinical-red/10 rounded-2xl p-4 hover:bg-white/[0.08] transition-all cursor-pointer">
<div class="flex justify-between items-start mb-2">
<h4 class="text-sm font-bold text-white">Pulmonary Embolism</h4>
<span class="text-[9px] font-bold text-clinical-red bg-clinical-red/10 px-2 py-0.5 rounded border border-clinical-red/20 uppercase">94% Confidence</span>
</div>
<p class="text-slate-400 text-[11px] leading-relaxed">Saddle embolus involving the bifurcation of the main pulmonary artery with extension into right and left main branches.</p>
</div>
<div class="glass-panel bg-white/[0.02] border-white/10 rounded-2xl p-4 hover:bg-white/[0.06] transition-all cursor-pointer">
<div class="flex justify-between items-start mb-2">
<h4 class="text-sm font-bold text-white">Right Ventricular Strain</h4>
<span class="text-[9px] font-bold text-slate-400 bg-white/5 px-2 py-0.5 rounded border border-white/10 uppercase">88% Confidence</span>
</div>
<p class="text-slate-400 text-[11px] leading-relaxed">Mild bowing of the interventricular septum to the left, indicating acute pressure overload.</p>
</div>
</div>
</div>
<div class="glass-panel rounded-3xl overflow-hidden border-primary/20 bg-gradient-to-b from-white/[0.03] to-transparent">
<div class="px-8 py-5 border-b border-white/5 flex justify-between items-center">
<h3 class="text-white font-medium text-xs flex items-center gap-2">
<span class="material-symbols-outlined text-primary text-sm">auto_awesome</span>
                    Patient-Friendly Narrative
                </h3>
<span class="text-[10px] font-bold text-slate-500 uppercase">Draft Generated</span>
</div>
<div class="p-10">
<div class="serif-report text-lg text-slate-100 italic">
                    "The diagnostic images of your chest demonstrate a <span class="text-white font-medium border-b-2 border-clinical-red/40 pb-0.5">blood clot</span> within the arteries leading to your lungs. This finding explains the recent symptoms and requires immediate medical attention. Your heart is currently showing signs of increased workload due to this blockage. Our clinical team has been alerted and is finalizing your treatment protocol."
                </div>
</div>
<div class="px-8 py-5 bg-white/5 border-t border-white/5 flex items-center gap-4">
<div class="flex-1 flex gap-2">
<button class="p-3 rounded-xl bg-white/5 hover:bg-white/10 border border-white/10 text-white transition-all">
<span class="material-symbols-outlined text-base">tune</span>
</button>
<button class="p-3 rounded-xl bg-white/5 hover:bg-white/10 border border-white/10 text-white transition-all">
<span class="material-symbols-outlined text-base">edit</span>
</button>
</div>
<button class="flex-[3] bg-primary hover:bg-primary/90 text-white text-[11px] font-bold py-3.5 rounded-xl transition-all flex items-center justify-center gap-3 shadow-xl shadow-primary/20 uppercase tracking-[0.15em]">
                    Approve &amp; Send to Patient
                    <span class="material-symbols-outlined text-sm">verified</span>
</button>
</div>
</div>
</div>
</main>
<footer class="p-6 border-t border-white/5 text-center">
<p class="text-[10px] text-slate-600 font-bold uppercase tracking-widest">Diagnostic Analysis Suite © 2024 • Clinical Decision Support System</p>
</footer>

</body></html>