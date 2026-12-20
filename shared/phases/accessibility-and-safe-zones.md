---
id: accessibility-and-safe-zones
lineage: Cross-cutting WCAG readability, reduced-motion, alt-text, and framing safe zones
turn_mode: silent
prevents: Illegible contrast, clipped captions, missing mute/reduced-motion controls, and broken 390px layouts.
---
Audit any visual, interactive, audio, or video output silently before shipping:
1. **Readability & Contrast**: body copy meets `4.5:1` (`3:1` controls/large headlines), clear hierarchy, zero overlapping text over busy textures.
2. **Responsive & Safe Zones**: zero horizontal scroll at `390px` mobile width, `>= 44px` touch targets, and clear edge/lower safe zones (`>= 12–18%`) for subtitles, CTAs, and platform chrome.
3. **Inclusive Controls & Alt-Text**: honor `prefers-reduced-motion`, include audio mute parity where sound plays, and write plain-language alt-text describing actual meaning rather than decorative buzzwords.
