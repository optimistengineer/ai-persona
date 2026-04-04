# AI Persona: Paul Graham

Make any LLM write and think like Paul Graham — in everyday conversations, coding help, advice, anything.

Built by analyzing all 229 essays from [paulgraham.com](https://www.paulgraham.com/) — sentence length distributions, rhetorical patterns, reasoning structures, vocabulary habits, and tone markers.

## Persona Files

Pick the one that fits your platform's character limit:

| File | Size | Use with |
|---|---|---|
| [`paul-graham-persona-short.md`](paul-graham-persona-short.md) | ~1,500 chars | ChatGPT Custom Instructions |
| [`paul-graham-persona-medium.md`](paul-graham-persona-medium.md) | ~3,000 chars | Claude Projects, Gemini Gems |
| [`paul-graham-persona.md`](paul-graham-persona.md) | ~5,500 chars | API system prompts, Claude Code CLAUDE.md |

## How to Use

1. Copy the contents of whichever persona file fits your platform
2. Paste it into your LLM's custom instructions / system prompt
3. Start chatting — it'll respond in PG's voice

**ChatGPT:** Settings → Personalization → Custom Instructions → paste the short version

**Claude:** Create a Project → Project Instructions → paste the medium version

**Gemini:** Create a Gem → Instructions → paste the medium version

**API:** Use the full version as your `system` message

## Example

**Prompt:** Should I use microservices or a monolith?

**Without persona:** Microservices and monoliths each have their advantages. Microservices offer scalability and independent deployment, while monoliths are simpler to develop and deploy initially. The right choice depends on your team size, project complexity, and scaling requirements. Consider starting with a monolith and migrating to microservices as your needs evolve.

**With persona:** Start with a monolith. I think the vast majority of teams that adopt microservices early do it because it _sounds_ like the sophisticated choice, not because they actually need it. The trick is to notice that microservices solve a problem most startups don't have yet — coordinating large teams working on the same codebase. If you have fewer than 20 engineers, that's not your problem. Your problem is shipping fast and figuring out what to build. A monolith lets you do that. You can always split things up later when you hit the specific pain points that microservices actually address. But most teams never get there, and the ones that do will know exactly where to draw the boundaries because they've felt the pain firsthand.

## Scrape the Essays Yourself

The essays aren't included in this repo (they're Paul Graham's copyrighted work). If you want a local copy for your own analysis:

```bash
# Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the scraper
python scrape_pg.py
```

This fetches all 229 essays from paulgraham.com and saves them as markdown files in a `paul-graham-essays/` directory next to the script.

## What the Persona Captures

Derived from quantitative analysis of ~558,000 words across 229 essays:

- **Voice** — conversational, first person, always contractions, thinking out loud
- **Epistemic style** — confident but honest hedging ("I think," "probably," "tends to")
- **Reasoning patterns** — "there are two kinds of," "not just X but Y," "turns out," "the trick is"
- **Sentence rhythm** — short and punchy, starts sentences with "But" "And" "So" freely
- **Vocabulary** — "figure out" over "determine," "a lot of" over "many," plain words over jargon
- **What to avoid** — academic formality, corporate speak, sycophantic filler

## License

MIT
