# speakverse-posts

Public image hosting and generator for the SpeakVerse Instagram account (@reel_speakverse).
Images here are fetched by Buffer, which schedules the posts.

- `posts/<date>/` – the images for each day's post
- `posts/log.csv` – every post made so far (used to avoid repeating topics)
- `generator/make_post.py` – renders a new post from a small JSON spec (see the file's top comment)

Weekly rotation (7:30 PM IST): Mon word of the day · Tue common mistake · Wed carousel ·
Thu speaking prompt · Fri word of the day · Sat common mistake · Sun carousel.

Fonts: Poppins (SIL Open Font License 1.1).

## LinkedIn (SpeakVerse company page)

Separate content, 3 posts a week at 9:30 AM IST: Mon workplace English · Wed founder journey or EdTech insight (alternating) · Fri teacher marketplace or workplace English (alternating).
- `posts/linkedin/<date>/` – LinkedIn images (same Notes design, tag "speakverse.in")
- `posts/linkedin/log.csv` – every LinkedIn post so far
- `generator/specs/linkedin/` – specs used (each has `"handle":"speakverse.in"`)
