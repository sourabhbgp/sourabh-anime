# Facts: everyday-ai-fridge-dinner

Every prompt, answer and claim on screen or in the voice, with where it came from.
AI output shown on screen is from a real run, saved in media/runs/.

| Claim or on-screen content | Value | Source |
|---|---|---|
| Fridge photo (hook, upload, scan) | `media/runs/01-fridge-photo/fridge.png` | **Generated** with ChatGPT image generation (run 01), a stand-in for a viewer's photo. Test reel only; a posted reel should use a real phone photo |
| The prompt typed on screen | "This is my fridge. What can I make for dinner tonight in under 30 minutes? Only use what you can see, plus basic spices. Give me 3 options." | run 02, `prompt.txt`, verbatim. The voice reads it without "tonight" and "This is my fridge" |
| "It reads every shelf": eggs, paneer, rice, spinach, carrots | ChatGPT listed eggs, paneer, cooked rice, tomatoes, onion, green bell pepper, coriander, yogurt, ginger, lemon, green chillies, spinach, carrots, milk | run 02, `answer.md` line 1 |
| "Carrots in the drawer" | carrots are in the lower right drawer of the photo and ChatGPT named them | photo + `answer.md` line 1 |
| Three dinners and times | Spicy egg fried rice 15 to 20 min; paneer bhurji rice bowl 20 to 25 min; quick palak paneer + rice 25 to 30 min | run 02, `answer.md` (source uses en-dashes; screen uses "to") |
| "ChatGPT's pick? The paneer bowl, because the rice is already cooked. Dinner in about twenty minutes." "ABOUT 20 MIN" stamp | "Paneer bhurji rice bowl, you already have cooked rice, so you can have dinner on the table in about 20 minutes with very little cleanup." | run 02, `answer.md`, "My pick tonight" |
| Dish photos (options cards, payoff) | `media/runs/03-dish-photos/` | **Illustrations generated** with ChatGPT image generation, not the cooked result of this plan |
