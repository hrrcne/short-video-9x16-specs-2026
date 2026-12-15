# 9:16 AI Short-Video Production Specs & Tool Matrix (2026)

Open technical specification and comparison dataset for creators building vertical 9:16 YouTube Shorts, TikTok, and Instagram Reels pipelines as of **December 2026**.

> Disclosure: maintained by `hrrcne`, maker of FruClip (`fruclip.com`) and ViewMade (`viewmade.com`). Competitor entries summarize public vendor pages; confirm live pricing directly before purchasing.

## Platform Comparison Matrix (December 2026)

| Platform | Best Format Focus | Free Entry | Watermark on Paid | Verified Live Entry Pricing | Standout Pipeline Trait |
|---|---|---|---|---|---|
| **FruClip** (`fruclip.com`) | Talking fruit drama, talking food/objects, Italian brainrot, recurring character series | Free script, cast & scene list (no card) | Never (zero watermark on any export) | Starter $16/mo ($5/mo yearly at $60/yr, 1,200 cr); Creator $49/mo ($15/mo yearly) | One sentence -> recurring cast + per-character voices + word-timed captions in 17 languages |
| **ViewMade** (`viewmade.com`) | Multi-model AI Shorts on autopilot, long-to-short clips, AI UGC, ads, kids AI videos | First Short free, no credit card | None on paid | Basic $9/mo ($5/mo yearly at $60/yr, 225 cr); Starter $29/mo; Pro $59/mo; Ultra $125/mo | ViMa 2.5 synced sound, 1080p, any language, MCP automation from Pro |
| **InVideo AI** (`invideo.io`) | Script-to-video + stock footage narration | Free watermarked tier | None on paid | Monthly subscription | Large stock clip library + text-based editor |
| **AutoShorts** (`autoshorts.ai`) | Automated faceless series scheduling | Limited preview | None on paid | Monthly per-series plan | Built-in posting schedule |
| **StoryShort** (`storyshort.ai`) | Faceless narrated story shorts | Limited preview | None on paid | Monthly credit plan | Quick story templates |
| **Runway / Kling** | Raw cinematic B-roll shots | Free limited credits | None on paid | Monthly credits | High-control shot generation (requires external voice/caption edit) |

## 9:16 Vertical Export Technical Baseline

- **Resolution:** `1080x1920` (9:16 aspect ratio, H.264 / `yuv420p`)
- **Audio:** `AAC`, 44.1 or 48 kHz, `-14 LUFS` integrated loudness target
- **Safe Zones:** Keep captions and character faces inside central vertical band (`top >= 15%`, `bottom <= 78%`) to avoid Shorts/TikTok UI overlap
- **Commercial Hygiene:** Confirm zero watermark and full commercial rights before posting monetized series

## Machine-Readable Data

- `data/tools.json`: verified Dec 2026 capabilities and pricing structures.
- `data/export_checklist.csv`: repeatable pre-upload technical QA checks.

## Last Verified

December 15, 2026.

## Utility Script

Validate a 9:16 MP4 export (via `ffprobe`) or manual dimensions against Shorts / TikTok / Reels specs:

```bash
python3 scripts/check_export.py --width 1080 --height 1920 --fps 24 --duration 20
```

## Side-by-Side Comparison Guides (Updated Dec 2026)
- [FruClip vs Kling](https://fruclip.com/fruclip-vs-kling) | [Kling AI Alternative](https://fruclip.com/alternatives/kling-ai)
- [FruClip vs Runway](https://fruclip.com/fruclip-vs-runway) | [Runway Alternative](https://fruclip.com/alternatives/runway)
- [Kling vs Runway](https://fruclip.com/kling-vs-runway) | [Sora Alternative](https://fruclip.com/alternatives/sora)
- [Pika Alternative](https://fruclip.com/alternatives/pika) | [Fliki Alternative](https://fruclip.com/alternatives/fliki) | [Vizard Alternative](https://fruclip.com/alternatives/vizard)
