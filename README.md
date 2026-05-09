# 🎴 Go Fish — Two-Player Card Game (Tkinter GUI)

A fully playable two-player Go Fish card game built with Python and Tkinter, featuring a graphical interface, automatic pair detection, turn management, and a peek mechanic.

---

## How to Run

**Requirements:** Python 3.x (Tkinter is included in the standard library — no extra installs needed)

```bash
python Go_Fish.py
```

---

## How to Play

- The game deals 7 cards to each player from a shuffled standard 52-card deck.
- Players take turns asking the opponent for a specific card rank using the dropdown menu.
- If the opponent has that rank, the cards are transferred. If not — **Go Fish!** — the current player draws from the deck.
- A player keeps their turn if they get a match or draw the exact rank they asked for.
- Pairs are automatically detected and removed from the hand; the pair count is updated live.
- The game ends when either player runs out of cards. The player with the **most pairs wins**.

---

## Features

- **Full deck logic** — 52-card deck (13 ranks × 4 suits), shuffled at game start
- **Automatic pair detection** — pairs are identified and removed from the hand immediately, score updates in real time
- **Turn-based system** — only the active player's cards are shown as clickable buttons; the opponent's cards are hidden behind 🂠 placeholders
- **Peek mechanic** — "Show Opponent's Cards" reveals the opponent's hand for 3 seconds, then auto-hides
- **Click-to-select** — clicking a card in your hand auto-fills the rank dropdown
- **Smart turn switching** — turn only switches on a missed ask with no lucky draw; staying on a hit or lucky match follows standard Go Fish rules
- **End game dialog** — displays final pair counts and declares the winner (or a tie) via a popup

---

## Project Structure

```
Go_Fish.py        # Single-file application — all game logic and GUI in one GoFish class
```

---

## Controls

| Control | Action |
|---|---|
| Rank Dropdown | Select the rank to ask the opponent for |
| Ask Button | Submit the ask and advance the game |
| Card Buttons | Click a card in your hand to auto-select its rank |
| Show Opponent's Cards | Peek at opponent's hand for 3 seconds |

---

## Known Limitations

- Two players must share the same screen (no network/AI opponent)
- No sound effects or animations
- Window size is fixed; large hands may overflow the frame

---

*Personal project — Tasmiya Fathima · 2024*
