# Facebook page

Set up 2026-10-06. Same brand as Instagram @sourabh.anime; posting is Sourabh's call, as everywhere.

## The page

- URL: https://www.facebook.com/sourabh.anime (page id 61595378240601), managed from Sourabh Kumar's profile.
- Name: "Sourabh Anime" at creation; change to "Sourabh | Animated Stories" (same as Instagram) requested
  2026-10-06, Facebook review up to 3 days. A name change locks the name for 60 days.
- Username: @sourabh.anime (matches Instagram).
- Category: Digital creator.
- Bio: "Learn AI through stories. Roz ke kaam, AI se aasaan. New Hindi episode every week."
- Website: https://www.instagram.com/sourabh.anime . No YouTube link (Sourabh: YouTube is not getting views).
- Profile picture: `brand/profile/profile-temp.png` (same as Instagram).
- Cover: "Sourabh / Animated Stories / Learn AI through stories / New Hindi episode every week" with Mummy,
  Papa, Beta. Made by `brand/facebook/make_cover.py` (image kept local). Text must stay clear of the
  profile picture at bottom left.
- Left empty on purpose: phone, email, address, WhatsApp, hours (nothing private; Sourabh: no email).
- Not done: inviting friends (sends messages for him).

## Old pages

Twentyfr, Guideonlinecourse and Tweksen to be deleted (Sourabh does it: Settings, Access and control,
Deactivation and deletion; the delete page is blocked for Claude). ChromeXT is kept.

## Posting order (decided 2026-10-06)

New page, zero followers, so strangers decide reach: lead with the most shared reel.

1. Reel three ("Kuch bhi ki saza", 5.7% shares per view on Instagram): **posted 2026-10-06 about 1:40 pm IST**,
   https://www.facebook.com/reel/972639058529413/ . Sourabh deleted it (few views) and it was **reposted
   2026-10-06 5:34 pm IST**: https://www.facebook.com/reel/1427065886293058/ , poster cover as thumbnail.
   A deleted reel's old link still opens for 30 days (trash); check the page's Reels tab, not the link.
2. Reel four part 1: one or two days later.
3. Reel four part 2: when finished.
4. Reel two (AC 16): moved up by Sourabh, **posted 2026-10-07 about 7:16 pm IST**,
   https://www.facebook.com/reel/1786914182543242/ , Instagram caption plus the music credit as the last line,
   AI label on, poster `cover/cover.png` as thumbnail.
5. Reel one: not posted (same story as reel three).

## How to post a reel (what worked)

- Use Sourabh's own Chrome (Claude in Chrome, the browser logged into sourabhbgp1994@gmail.com); the
  chrome-devtools Chrome is not logged into Facebook.
- Upload on facebook.com/reels/create/ while acting as the page. The Claude in Chrome upload tool caps a file
  at 10 MB and the MP4 is about 100 MB, so: `split -b 9000000` the MP4 in the scratchpad, add a hidden
  `<input type=file>` to the page that stores each piece's arrayBuffer, upload the pieces one by one, join them
  into `new File([...], 'final.mp4', {type:'video/mp4'})`, check the size, then set it on Facebook's video
  input with a DataTransfer and fire `change` (worked 2026-10-07).
- Next, Next, then paste the Instagram caption from the reel's `publish.md` (music credit stays the last line),
  turn "Add AI label" on, wait for "Your reel is safe to publish!", then Post.
- **Do not set a custom thumbnail while the video is still uploading:** saving the thumbnail closed the
  whole composer and the first upload was lost. Post first; change the thumbnail afterwards if needed.
- After Post, leave that tab alone; check from another tab (page Reels tab or Content Library).
- **Thumbnail after posting:** Professional dashboard, Content Library, the reel's "...", Edit post, Thumbnail,
  "Choose a thumbnail", Upload the reel's `cover/cover.png` (same 9:16 poster as Instagram), Save. Business
  Suite's Edit Post cannot change it (video edit greyed out), and the reel viewer's menu has no option.
- **AI label: always ON.** Meta requires it for realistic-sounding AI audio (our ElevenLabs voices), and the
  ChatGPT art carries C2PA signals Meta reads anyway. Matches the caption's AI line.
