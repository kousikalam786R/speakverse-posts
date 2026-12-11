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

LinkedIn presents SpeakVerse as a product and company, NOT English tips (those belong to Instagram/Facebook).
3 posts a week at 9:30 AM IST: Mon product spotlight · Wed who it's for (use cases) · Fri building SpeakVerse
(milestones, updates, product decisions, teachers and institutes).
- Design: "Sky" cards (sky-blue clouds or night blue, Nunito Black headlines, big tilted phone, 3D Fluent emoji from `generator/objects/linkedin/`) – `generator/make_linkedin.py`
- Real app screenshots: `generator/screenshots/`
- `posts/linkedin/<date>/` images · `posts/linkedin/log.csv` log · `generator/specs/linkedin/` specs
