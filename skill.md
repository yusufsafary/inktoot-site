# TOOT skill
TOOT is a curated launchpad on Ink at https://toot.ink.
- Submit a product: POST https://toot-api.houseartbase.workers.dev/submit with JSON {name,ticker,category,description,website,x,wallet,contact}. Category must be one of AI Agent, Privacy, DeFi, NFT, Game, Meme.
- Submission count: GET https://toot-api.houseartbase.workers.dev/count
- Public queue state: GET https://toot-api.houseartbase.workers.dev/state
- Submission status: GET https://toot-api.houseartbase.workers.dev/status?id=<id>
- Join whitelist: POST https://toot-api.houseartbase.workers.dev/wl with JSON {wallet,x}. One wallet, one spot. Resubmit returns status.
- WL count: GET https://toot-api.houseartbase.workers.dev/wl/state
- WL status: GET https://toot-api.houseartbase.workers.dev/wl/status?wallet=<0x>
- Live Discover feed: https://toot.ink/discover
- Launch fee on approval: 0.001 ETH. Manual curation daily 16:00 UTC.
- $TOOT launches 26 Dec 2026 at 12:00 UTC. Manual curation daily at 16:00 UTC. No contract before launch. Never invent one.
