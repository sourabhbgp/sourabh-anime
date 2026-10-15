# Bio link revenue ideas (research, 2026-10-15)

Read on demand. Creative strategy only; nothing here is built or decided.

## The volume we are working with (hypothesis, to be checked)

- Profile visits: about 10K to 17K a day (99% of views are non-followers).
- Bio link CTR benchmark found: about 2 to 4% of link-page views, top accounts 8 to 10% (Linkie, secondhand; no source gives taps per profile visit). Treat 2 to 4% of profile visits as a guess.
- So roughly **200 to 700 bio taps a day**. At a 1 to 3% buy rate that is **2 to 20 orders a day**. At Rs 49 that is Rs 100 to 1,000 a day before fees.
- Honest read: this is pocket money now. The first tests are to learn **whether this audience pays at all and for what**, not to earn. The API bio tap count confirms or kills the top of this funnel in the first week.

## The constraint that decides most of the list: marginal cost per order

- **Template products** (a pre-made video, a PDF, a sticker pack, a name added as on-screen text by an ffmpeg script) cost almost nothing per extra sale.
- **Made-to-order** products (a custom cartoon of the buyer's family, a voice that says the mother's name) cost a ChatGPT-in-Chrome session (minutes of image generation, retries, rate limits on his account) and ElevenLabs credits per order. At Rs 99 to 199 they do not close, and they eat the time the weekly reel needs.
- **ElevenLabs math:** the Starter plan is about 30,000 credits a month, and the reels already use most of it. A 20 to 30 second personalised wish is about 300 to 450 characters per take, more with retakes. Even if 10,000 credits were spare, that is about 20 to 25 voiced orders a month. So anything personalised is **name as on-screen text only, never spoken**.
- **Privacy:** any product built from buyers' family photos means holding strangers' faces, often children and elderly parents. That collides with "nothing private" in spirit, needs a deletion rule, and invites "they took my photo" complaints in Indian AI-photo scam season (Aaj Tak ran Ghibli photo scam warnings in 2025). High brand risk.

## Payment rail (Sourabh's side effects)

- **UPI QR or UPI intent link plus WhatsApp delivery:** zero fee, no platform, but manual delivery and no reliable order counter. Fine for 5 orders, breaks at 50.
- **Hosted page with auto delivery** (Topmate about 10% on profile sales; Superprofile, Cosmofeed similar; Gumroad 10% + $0.50, UPI supported; Razorpay Payment Pages about 2% + GST after a 90 day 0% welcome offer): UPI checkout, instant download, a built-in order count. Needs his account, PAN/bank KYC. **Recommended** because it gives the conversion number.
- UPI MDR news is mixed (a reported 0.4% for large merchants from 2026-10-15; small merchants stay at zero). Irrelevant at our size; verify on the dashboard.
- Payment pages are not part of the build pipeline, so the free/open-source tools rule does not apply to them.
- These steps are his: creating the account, KYC, bank link, and changing the bio link.

## Bio promise check

The bio says "Learn AI through stories / Roz ke kaam, AI se aasaan". A festival wish video or sticker pack does not read as that promise. Either each product carries a small "make it yourself with ChatGPT" part (a prompt card inside), or the bio copy changes. That copy change is his call; this doc assumes the first option.

## Scoring

1 to 5 each, 5 is best. **Fit** = matches why they come (family emotion, simple AI help, not becoming creators). **Pay** = willingness to pay Rs 0 to 199 in India. **Effort** = easy to make and maintain. **Friction** = smooth on mobile with UPI. **Risk** = safe for the brand. **Evidence** = similar things are known to sell. **Cost** = low marginal cost per order. Max 35. **A Risk score of 2 or below, or a Pay score of 1, vetoes an idea whatever its total** (that is why idea 10 at 24 is killed while idea 6 at 25 survives as bonus content).

| # | Idea | Fit | Pay | Effort | Friction | Risk | Evidence | Cost | Total | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Festival wish videos starring the family (Diwali pack) | 5 | 4 | 4 | 4 | 5 | 3 | 5 | **30** | Test now |
| 2 | "Mummy ka birthday surprise kit" | 5 | 3 | 4 | 4 | 4 | 2 | 5 | **27** | Test after Diwali |
| 3 | Free sticker pack + WhatsApp channel funnel | 4 | n/a (free) | 4 | 4 | 5 | 3 | 5 | **25+** | Test now, as the baseline |
| 4 | Name-on-screen wish video for her mother (personalised tier) | 5 | 4 | 3 | 3 | 4 | 3 | 4 | **26** | Add-on to #1, capped |
| 5 | Forwardable "Mummy-Papa ke liye ChatGPT" Hindi lesson videos | 4 | 2 | 3 | 4 | 5 | 2 | 5 | **25** | Free funnel later |
| 6 | Hindi prompt card pack for home ("ghar ke kaam") | 3 | 2 | 4 | 4 | 4 | 3 | 5 | **25** | Weak as paid; use as a bonus inside #1 and #2 |
| 7 | "Apni family ka cartoon khud banao" Hindi guide | 3 | 2 | 4 | 4 | 3 | 2 | 5 | **23** | Kill as paid: free Ghibli guides everywhere |
| 8 | Tip jar / UPI support ("chai pila do") | 2 | 1 | 5 | 5 | 3 | 1 | 5 | **22** | Footer only, never a test |
| 9 | Paid next part / early access (IG Subscriptions, Rs 89 tier) | 3 | 2 | 3 | 3 | 2 | 2 | 5 | **20** | Kill now: paywalls reach on a 99% non-follower account |
| 10 | Affiliate links for things in reels (kurta, cake tools) | 2 | 3 | 4 | 5 | 2 | 3 | 5 | **24** | Kill: reads as selling, trust cost > tiny commission |
| 11 | Custom AI cartoon of the buyer's own family | 5 | 3 | 1 | 2 | 1 | 3 | 1 | **16** | Kill: per-order cost, privacy, his ChatGPT account limits |
| 12 | Custom voiced birthday video for her mother | 5 | 3 | 1 | 2 | 3 | 2 | 1 | **17** | Kill: ElevenLabs credits, made-to-order time |
| 13 | Printable festival greeting cards | 2 | 1 | 4 | 1 | 5 | 2 | 5 | **20** | Kill: mobile-only audience does not print; digital card goes into #1 |
| 14 | Merch (mugs, cushions "Meri Mummy") | 3 | 2 | 2 | 2 | 3 | 2 | 2 | **16** | Kill: shipping, returns, margin; revisit at 100K+ |
| 15 | Mother's name in the next reel's background, paid slot | 4 | 3 | 4 | 3 | 1 | 1 | 4 | **20** | Kill: breaks the "no real person's name on screen" hard rule |
| 16 | Regional language versions as a product | 2 | 1 | 1 | 3 | 4 | 1 | 2 | **14** | Kill as revenue; it is a growth question |

## Notes per idea

1. **Festival wish videos (Diwali pack).** Diwali 2026 is Sunday 8 November (Dhanteras Fri 6 Nov, Govardhan 9 Nov, Bhai Dooj Tue 10 Nov per Kissht and Dekhopanchang; Chhath mid Nov). Indians already send wish videos on WhatsApp by the dozen (CapCut has endless free Hindi templates), so the behaviour exists. Our edge: the same Mummy, Papa, Beta and Neha they cried with, in vertical 9:16 sized for WhatsApp status. Five short videos (Dhanteras, Diwali, Govardhan, Bhai Dooj, Chhath), generic lines voiced once ("Happy Diwali" from the family), so ElevenLabs cost is one-time. Free CapCut templates are the competitor, so price must stay small. Evidence: Rs 99 digital packs sell on Gumroad; Indian video invite sellers on WedMeGood charge Rs 499 and up for custom work, which says the market pays for "animated + personal".
2. **Mummy birthday surprise kit.** Directly productises the 3.6M-view reel and the comments ("meri mummy bhi..."). Contents: a one-page Hindi plan (what the son did in the reel, as steps), 8 to 10 ChatGPT prompts for a wish, a poem, a menu, a gift idea, plus one wish video with the family and a phone-sized card. Teaches AI, so it matches the bio. Evidence is thin (no Indian comparable found), which is exactly why it is worth a test.
3. **Free stickers + WhatsApp channel.** Found no paid WhatsApp sticker model in India; stickers are a free gift, not a product. A WhatsApp channel is the one place we can reach people without the algorithm, which is the asset the later paid items need. Measures pure click intent with zero price, so it is the baseline for reading #1.
4. **Name-on-screen tier.** The buyer's mother's or family's name appears as on-screen text in the wish video (ffmpeg drawtext, a script, one minute per order). Never spoken. Only the buyer's own family name, typed by the buyer, sent only to the buyer; not posted anywhere, so the "nothing private on screen" rule (about our public videos) is not touched, but delete the inputs after delivery. Cap at 20 a day so it does not eat reel time.
5. **Forwardable lessons for parents.** Daughters 18 to 34 want their parents to use their phones better. A 60 second Hindi video with the family showing Mummy how to ask ChatGPT one thing, made to be forwarded. Strong fit with the channel purpose, weak willingness to pay; keep free, later.
6. **Prompt pack.** Only about 1% of comments ask about tools; Rs 99 prompt packs exist but sell to people who want to earn, not to our viewers. Bonus content, not the product.
7. **Family cartoon guide.** The 2025 Ghibli wave left free Hindi how-tos on Aaj Tak and Digit. Nobody pays for that now.
8. **Tip jar.** No evidence that emotional-story viewers in India tip strangers through a bio link. Costs nothing to add later.
9. **Paid next part.** Instagram Subscriptions was introduced in India at Rs 89 a month (2022 reports); it works for finance and career creators with loyal followers. We are an 18-day-old reach machine; paywalling part 2 cuts the shares that drive growth.
10. **Affiliate.** Small commissions, and "link mein kurta" reads as a shop. Hurts the story trust that is the whole asset.
11. **Custom family cartoon.** Comparable digital portraits sell at about Rs 900 to 1,000 on Etsy, 2 to 7 day turnaround. Real demand, wrong economics for us: it needs photos of strangers (privacy, children), many ChatGPT generations per order on his account, and quality disputes. If ever tested, only at Rs 499+ with a strict cap, which the audience price ceiling makes unlikely.
12. **Custom voiced video.** Fiverr custom-song gigs run up to about $50; a freelancer quoted Rs 1,500 for a 30 s custom animated birthday video. People pay, but at Rs 199 we lose money and credits.
13 to 16. Killed for the reasons in the table.

## The "which app do you use?" askers (added same day)

New evidence: 10 to 20+ DMs asking which app makes these videos, plus about 1% of comments.

**How big is this segment?** 18 days x 10K to 17K profile visits is roughly 180K to 300K visits. 20 DMs is about **0.01% of visits**, maybe 1 asker a day. Even if 10x more are curious and never DM, it is a side audience next to the family-emotion majority. Real, motivated, small.

**What the market looks like:** crowded and hustle-flavoured. Free Hindi YouTube guides ("AI Cartoon Video se Lakhs mein kamao, 100% FREE"), Superprofile pages selling AI video courses at Rs 397 with "Rs 35,000 value" bundles and "5000+ ready-made reels", Hindi Udemy AI cartoon courses with 39 and 181 students, Gumroad AI 3D cartoon courses at about $99, a Rs 8,000 AI film course. No verified earnings figures for any Indian seller. Price points Rs 397 to 499 do exist for this buyer.

**Honesty problem:** our workflow is not a mobile app. It is ChatGPT images, ElevenLabs, code-based animation (HyperFrames) and ffmpeg on a laptop. A "simplified mobile workflow" (ChatGPT image + a voice app + CapCut) would teach something we do not use, and the result would not look like our reels. Selling that under our name breaks the spirit of "every AI feature shown is real". Also, a guide built from screenshots of ChatGPT, ElevenLabs or CapCut runs into "no third-party UI filmed"; it would need our own redrawn illustrations.

| # | Idea | Fit | Pay | Effort | Friction | Risk | Evidence | Cost | Total | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 17 | Hindi "make AI cartoon story reels" guide or template pack, Rs 99 to 499 | 2 | 3 | 2 | 4 | 2 | 3 | 5 | **21** | Park. Fails brand fit (puts the account in the "earn lakhs with AI" crowd), workflow honesty, and segment size. Revisit only if askers pass about 100 a month |
| 18 | Referral links for the tools (ElevenLabs etc.) | 2 | 3 | 5 | 2 | 4 | 3 | 5 | **24** | Do, but not in the bio: put in a saved DM reply. Earns almost nothing |
| 19 | Free WhatsApp/Telegram group for the askers | 3 | n/a | 2 | 4 | 3 | 2 | 4 | **18+** | Kill as a group (moderation, support load, spam). Fold into the one-way channel from Top 3 #2 |

- **17, if it ever happens:** an honest Rs 199 "How we make it" PDF that says plainly it needs a laptop, lists the real free tools, and shows our own drawn steps; no earnings claims, ever. Not before the main audience's products are tested.
- **18:** ElevenLabs pays 22% recurring for 12 months via PartnerStack (11% on Business tier, 90 day cookie, $5 minimum payout; sources disagree slightly, verify). A Starter plan is about $5 to 6 a month, so about $1.2 a month per referral; 20 referrals is roughly Rs 2,000 a month at best. Friction is high: ElevenLabs bills in USD by card, and many Indian mobile users have no international card. Disclose it as a referral link. ChatGPT has no comparable public affiliate program found.
- **19:** a two-way group of strangers asking tool questions becomes free tech support and spam to police, every day. A one-way WhatsApp channel with one pinned honest "how it's made" post and the referral link answers every DM with one link and costs nothing to run.
- **Cheapest correct move now:** a saved DM reply ("ChatGPT images, ElevenLabs voices, aur hamara apna animation code; ek app nahi hai") that links to the channel post. Count DMs and channel post taps for a month before building anything for this segment.

## Top 3 to test first

### 1. Diwali wish pack (live by 2026-10-22)
- **Build:** 5 vertical 10 to 15 s videos reusing existing character art and lip-flap mouths, one festival background grid (one ChatGPT image, 4 panels), one-time generic voice lines (under 1,000 ElevenLabs characters total), music that needs no credit line: a Gemini Lyria instrumental (approved), or a CC BY track only with the credit burned into a 1 s end card, because a forwarded WhatsApp video carries no description. Add a 1-page "Apni wish ChatGPT se likho" prompt card (keeps the bio promise). HyperFrames render, about 1.5 to 2 days of agent time.
- **Price:** Rs 49 for the pack of 5 (instant download). Add-on tier from idea 4: Rs 99 with the family's name as on-screen text in the Diwali video, delivered within 24 h, capped at 20 a day.
- **Sell surface:** one hosted product page (Topmate or Superprofile style) with UPI. One reel or story near 25 Oct shows the family wishing, ends "link bio mein".
- **Measure:** bio link taps per day from the API (before vs after), plus orders from the page dashboard. Conversion = orders / taps. Kill line: under 0.5% of taps buying by 5 Nov.

### 2. Free sticker pack + WhatsApp channel (live by 2026-10-20, baseline)
- **Build:** 12 to 15 stickers cut from existing approved art (faces and reactions, Hinglish text like "Kuch v"), webp per WhatsApp rules. A raw webp folder does not install into WhatsApp, so delivery is a Sticker.ly pack link (free, common in India, one tap to add); publishing WhatsApp's open-source sticker sample app on Play Store is the FOSS route but takes more than a week. Plus a WhatsApp channel named after the account. Half a day with Sticker.ly.
- **Price:** free.
- **Also:** one pinned "How it's made" channel post for the app askers (honest tool list, ElevenLabs referral link disclosed), and the saved DM reply points there.
- **Measure:** bio taps, pack downloads (a counted short link), channel followers after 7 days. This is the zero-price click rate; if #1 gets taps but no buyers, the problem is price or product, not the link.

### 3. Mummy birthday surprise kit (live in the week after Diwali)
- **Build:** a 4 to 6 page phone-sized Hindi PDF (romanised alongside), 10 prompts, one wish video with the family, one phone card. Reuses the birthday reel art. About 1 day.
- **Price:** Rs 79 (test Rs 99 in week two).
- **Sell surface:** pinned to the bio page; mentioned only in the caption of the birthday reel family (no in-reel selling).
- **Measure:** bio taps on days the birthday reels are re-shared, orders, and refund or complaint count. Evergreen, so watch 30 days, not 7.

## What to decide (his calls)

1. Which payment page account to open (KYC is his), and creating the WhatsApp channel and Sticker.ly account (logins).
2. Whether the bio copy changes or each product carries the "make it with ChatGPT" part.
3. Whether any personalised tier is allowed at all (idea 4); recommended only as text, capped.

## Sources

- [Linkie: bio link CTR 2 to 4%](https://linkie.bio/blog/how-to-get-more-clicks-from-instagram-bio)
- [Gumroad alternatives for Indian creators (Topmate, Gumroad fees, UPI)](https://superprofile.bio/compare/gumroad-alternatives-india.md)
- [BCG via BoomLive: only 8 to 10% of Indian creators earn steadily](https://www.boomlive.in/web-stories/news/only-810-of-indian-creators-earn-steady-income-bcg-report-2432)
- [Gumroad Rs 99 prompt pack example](https://youarebillionaire.gumroad.com/l/sigys)
- [Hinglish ChatGPT prompts for Indian small business, $4](https://gudbooksbyguary.gumroad.com/l/100-AI-Prompts-Business)
- [Etsy digital cartoon portrait, Rs 961](https://www.etsy.com/hk-en/listing/1178875343/cartoon-avatar-create-a-custom-cartoon)
- [Freelancer.in custom animated birthday video, Rs 1,500](https://www.freelancer.in/projects/video-production/animated-birthday-greeting)
- [Fiverr custom song gig, India seller](https://fiverr.com/suryavgaur/make-a-custom-song-for-any-occasion)
- [CapCut free Hindi birthday wish templates](https://www.capcut.com/explore/happy-birthday-wishes-video-in-hindi)
- [WedMeGood: e-card Rs 2,500, animated invites Rs 5,000 to 15,000](https://www.wedmegood.com/profile/Meraki-Dezign-125160)
- [Instagram Subscriptions at Rs 89 (TechRadar)](https://www.techradar.com/news/instagram-teases-subscription-model-at-rs89-per-month)
- [Exchange4Media on subscription earnings](https://www.exchange4media.com/digital-news/rs-15-lakh-a-month-creators-rake-in-big-bucks-with-subscription-model-143494.html)
- [WhatsApp artist sticker packs for payments in India](https://www.androidpolice.com/whatsapp-adds-colorful-sticker-packs-to-push-its-payment-service-in-india-/)
- [Aaj Tak: Ghibli photo privacy scam warning](https://www.aajtak.in/technology/tech-news/story/ghibli-goes-viral-and-beware-of-privacy-scam-how-ai-is-stealing-your-face-without-permission-ttecr-dskc-2205279-2025-04-01)
- [Superprofile AI video course, Rs 397](https://superprofile.bio/vp/🚀-ai-video-creation-course)
- [Superprofile AI image-to-video course with ready-made reels bundle](https://superprofile.bio/vp/ai-image-to-video-course-join)
- [Udemy Hindi AI 3D cartoon animation course](https://www.udemy.com/course/ai-3d-cartoon-animation-video-course/)
- [Udemy Hindi AI animal video course](https://www.udemy.com/course/animal-video-mastery/)
- [Gumroad AI 3D animation course](https://nandankrr.gumroad.com/l/ai3danimation)
- [Free Hindi "AI cartoon video se lakhs" guide (summary)](https://www.chaindesk.ai/tools/youtube-summarizer/ai-cartoon-video-lakhs-complete-ai-animation-course-100-free-so-easy-0UW3_3EGETU)
- [Rajeev Mehta AI film course, Rs 8,000](https://www.learn.rajeevmehta.in/?p=89070)
- [ElevenLabs affiliate program on PartnerStack](https://market.partnerstack.com/page/elevenlabsinc)
- [Razorpay: UPI MDR and platform fees](https://razorpay.com/blog/upi-mdr-for-merchants-in-payment-gateway-explained/)

Gaps: no source for taps per profile visit, no Indian comparable for a paid "surprise kit", no evidence of paid WhatsApp stickers in India.
- [Dekhopanchang: Diwali 2026](https://dekhopanchang.com/en/festivals/diwali), [Kissht: Diwali 2026 schedule](https://www.kissht.com/blog/diwali-2026-date-and-lakshmi-puja-timing)
