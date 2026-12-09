# speakverse-posts

Public image hosting and generator for the SpeakVerse Instagram account (@reel_speakverse).
Images here are fetched by Buffer, which schedules the posts.

- `posts/<date>/` – the images for each day's post
- `posts/log.csv` – every post made so far (used to avoid repeating topics)
- `generator/make_post.py` – renders a new post from a small JSON spec (see the file's top comment)

Weekly rotation (7:30 PM IST): Mon word of the day · Tue common mistake · Wed carousel ·
Thu speaking prompt · Fri word of the day · Sat common mistake · Sun carousel.

Fonts: Poppins (SIL Open Font License 1.1).
