"""December 2026 content calendar for @laurelksanti: posting dates, captions, hashtags, Story sticker notes.
python3 calendar.py -> calendar.json (read by the calendar page)
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

WEEKS = [
    ("Week 1 · Dec 7–13", "Survival-mode season", "December stress, under-eating and cortisol. Builds trust before the big asks."),
    ("Week 2 · Dec 14–20", "Holiday plates", "Protein, blood sugar and enjoying the food without guilt. Launches the lab-testing offer in Stories."),
    ("Week 3 · Dec 21–27", "Rest and reflect", "Solstice, coffee, Christmas, and the patterns Laurel saw in 2026. Starts the “5 women” call-out."),
    ("Week 4 · Dec 28–31", "Calling in 2027", "Resolutions done right, the 5-women spots, and the testing offer."),
]

ITEMS = [
    # ---------------- WEEK 1 ----------------
    dict(week=0, date="Mon 7 Dec", kind="story", id="s01-energy-poll", title="Energy check-in poll",
         purpose="Familiarity", cta="Poll",
         sticker="Add a Poll sticker in the space under the text: “Running on empty 🪫” / “Holding up 🔋”. Then DM a few of the women who vote “running on empty”."),
    dict(week=0, date="Tue 8 Dec", kind="reel", id="r01-undereating", title="Under-eating keeps you stuck",
         style="Bold white text with navy outline", purpose="Reach (mistake hook)", cta="Follow",
         caption="""Under-eating is the fastest way to stay overweight while always feeling hungry. 🍽️

“I barely eat, so why won’t the weight move?”

I hear this every single week. Coffee until 2pm. A salad for lunch. Starving by 8pm, then grazing until bedtime. And the scale hasn’t moved in months.

Here’s what’s really going on. When you eat too little for too long, your body switches into survival mode:

→ Cortisol, your main stress hormone, goes up
→ Your thyroid can slow down to save energy
→ Hunger hormones get louder, so the cravings hit hard at night
→ You lose muscle, and that lowers how much energy you burn at rest

Your body isn’t broken. It’s protecting you.

The fix usually isn’t eating less. It’s eating enough, and eating earlier. When my clients start with a proper breakfast with 25–30g of protein and regular meals, the evening cravings often settle within a couple of weeks and their energy comes back.

Follow @laurelksanti for real, no-nonsense hormone and nutrition tips from a dietitian 🤍""",
         tags="#hormonehealth #perimenopause #weightlossover40 #undereating #womenshealth",
         alt="Laurel Santiago, dietitian-nutritionist, eating breakfast at home with the text: under-eating is the fastest way to stay overweight while always feeling hungry."),
    dict(week=0, date="Wed 9 Dec", kind="story", id="s02-client-story", title="Client story: “I eat like a bird”",
         purpose="Enquiries", cta="DM HORMONE",
         sticker="No sticker needed; the DM keyword is on screen. Swap the quote for a real thing a client said this week if you have one."),
    dict(week=0, date="Thu 10 Dec", kind="carousel", id="holiday-habits", title="5 December habits wrecking your hormones",
         style="Brand carousel, 7 slides", purpose="Saves", cta="Book the Hormone Assessment",
         caption="""5 December habits quietly wrecking your hormones (and what to do instead) 🎄

December is a lot. Parties, late nights, cookies on every surface, and a to-do list that never ends. It’s no wonder so many women tell me they feel “off” this time of year.

Last December, a client came to me exhausted, waking at 3am and craving sugar all afternoon. She wasn’t doing anything “wrong”. She was skipping lunch to save room for parties, living on coffee and saying yes to everything. Small changes to just two of these habits made a huge difference to how she felt by January.

Swipe through for the 5 I see most:

1. Skipping meals to “save” calories → eat a protein-rich meal before you go
2. Running on coffee and cookies → breakfast first, then coffee
3. Cutting sleep to get it all done → protect a wind-down hour
4. Saying yes to everything → choose the events that matter
5. Waiting until January → get answers now

Which one is you? Be honest 👇

If you want a plan that fits your December (and your body), that’s exactly what my Hormone Assessment is for. Book via the link in bio.""",
         tags="#hormonebalance #perimenopause #holidaystress #cortisol #womenshealth",
         alt="Seven-slide carousel with Laurel Santiago in a red sweater listing 5 December habits that affect women’s hormones and what to do instead."),
    dict(week=0, date="Fri 11 Dec", kind="story", id="s03-cortisol-quiz", title="Stress-hormone quiz",
         purpose="Familiarity", cta="Quiz", style="2 image frames: question, then answer", slides=2,
         sticker="Frame 1: add a Quiz sticker in the empty space under the question with the options “Skipping breakfast” (set as correct) / “A 20-minute walk”. Frame 2: post straight after, as the answer reveal."),
    dict(week=0, date="Sat 12 Dec", kind="reel", id="r02-stress-signs", title="Signs stress is running your hormones",
         style="List reel, white text with navy outline", purpose="Saves + enquiries", cta="Book the Hormone Assessment",
         caption="""Signs stress is running your hormones this December 👇

→ Wired at night, tired all day
→ Waking up at 3am
→ Craving sugar by 4pm
→ Bloated by the evening
→ Snapping at the people you love

Cortisol is your main stress hormone. It isn’t the villain. You need it to wake up, focus and get through a busy day. The problem is when it never gets a chance to come down.

Back-to-back plans, late nights, skipped meals and extra coffee all keep it switched on. And because cortisol talks to your blood sugar, your sleep and your sex hormones, you feel it everywhere.

I see it every December. One woman I worked with was sure her hormones were “broken”. In reality she was running on four coffees and no lunch. Once we fixed her meals and her mornings, her 3am wake-ups eased off.

If 2 or more of these sound like you, let’s look at what’s actually going on. Book your Hormone Assessment via the link in bio 🤍""",
         tags="#cortisol #hormonehealth #perimenopause #stressmanagement #womenover40",
         alt="Laurel Santiago in a red sweater with a list of signs stress is affecting your hormones: wired at night, waking at 3am, sugar cravings, bloating, irritability."),
    # ---------------- WEEK 2 ----------------
    dict(week=1, date="Mon 14 Dec", kind="reel", id="r03-protein", title="Ignoring protein",
         style="Navy-on-blush brand boxes (new style to test)", purpose="Shares", cta="Send to a friend",
         caption="""Ignoring protein is the fastest way to lose muscle while always craving sugar. 🍳

Most women I work with are eating way less protein than they think. Toast for breakfast, a salad for lunch, a little chicken at dinner. It looks healthy, but it often adds up to less than half of what they need.

Why it matters, especially after 40:

💛 Protein helps you hold on to muscle, and muscle supports your metabolism and blood sugar
💛 It keeps you full, so you’re not raiding the cupboard at 4pm
💛 It helps steady your blood sugar, which means fewer energy crashes and sugar cravings

My simple rule: aim for 25–30g at every meal. That looks like 3 eggs with Greek yogurt, a palm-and-a-half of chicken or fish, or a protein-rich smoothie.

Send this to the friend who lives on toast and coffee 😉""",
         tags="#protein #proteinforwomen #perimenopause #bloodsugarbalance #dietitian",
         alt="Laurel Santiago eating from a bowl with the text: ignoring protein is the fastest way to lose muscle while always craving sugar. Aim for 25 to 30 grams at every meal."),
    dict(week=1, date="Tue 15 Dec", kind="story", id="s04-plate-poll", title="Holiday plate poll",
         purpose="Familiarity", cta="Poll",
         sticker="Add a Poll sticker over the plate area: “Turkey 🦃” / “Stuffing 🥖”. Fun only, no sell."),
    dict(week=1, date="Wed 16 Dec", kind="reel", id="r04-be-good", title="Why I don’t say “be good”",
         style="Personal Story style (white text boxes)", purpose="Trust / familiarity", cta="Follow",
         caption="""Why I never tell my clients to “be good” over the holidays 🎄

Because “being good” usually looks like this: skip breakfast, push through lunch, “save” yourself for the party… then arrive starving and feel completely out of control.

Then comes the guilt. And the “I’ll start again on Monday”.

I’ve watched this cycle play out for years, and it never ends well for your hormones or your mood. A day of restriction followed by a big night spikes your stress hormones and sends your blood sugar on a rollercoaster.

Here’s what I tell my clients instead:

✨ Eat normally on the day of the event, including protein at breakfast and lunch
✨ Enjoy the dinner, the cookies and the people
✨ Go back to your usual meals the next day. No punishment, no detox

One meal doesn’t undo your progress. The panic and the restriction around it do far more damage.

Follow @laurelksanti for more food freedom with your hormones in mind 🤍""",
         tags="#foodfreedom #hormonehealth #holidayeating #perimenopause #dietitian",
         alt="Laurel Santiago in a winter headband in a festive shop, with text about why she never tells clients to be good over the holidays."),
    dict(week=1, date="Thu 17 Dec", kind="story", id="s05-lab-offer", title="Lab-testing offer launch",
         purpose="Enquiries", cta="DM LABS",
         sticker="Optional Link sticker to your booking page under the text. Fill in the real offer details in your DM replies (price, which panels, end date)."),
    dict(week=1, date="Fri 18 Dec", kind="carousel", id="party-plate", title="Holiday party plate guide",
         style="Brand carousel, 7 slides (food cover)", purpose="Saves", cta="Follow",
         caption="""How to build a holiday party plate that won’t crash your blood sugar 🥗🦃

Save this one for your next party.

You don’t need to skip the buffet or bring your own sad salad. You just need a little order to how you fill your plate:

1️⃣ Start with protein: turkey, salmon, shrimp, eggs or cheese
2️⃣ Fill half your plate with veg: salads, roasted veg, crudités
3️⃣ Pick your favourite carb, not every carb
4️⃣ Eat slowly, then decide on seconds
5️⃣ Have dessert after the meal, not on an empty stomach

Why does the order matter? Protein and fibre slow down how quickly sugar reaches your blood. That means steadier energy, fewer cravings later, and no 9pm crash on the sofa.

At my own family dinners I fill my plate with protein and veg first, then I go back for the stuffing, because the stuffing is the best bit 😄

Follow @laurelksanti for more simple, real-life hormone tips. No food rules, no guilt.""",
         tags="#bloodsugarbalance #holidayeating #hormonehealth #perimenopause #nutritiontips",
         alt="Seven-slide carousel showing a holiday food spread and Laurel Santiago holding a plate, explaining 5 steps to build a party plate for steady blood sugar."),
    dict(week=1, date="Sat 19 Dec", kind="story", id="s06-saturday-reset", title="Saturday reset",
         purpose="Familiarity", cta="Question box",
         sticker="Add a Question sticker under the text: “My non-negotiable is…”. Reshare a few answers tomorrow."),
    # ---------------- WEEK 3 ----------------
    dict(week=2, date="Mon 21 Dec", kind="reel", id="r05-rest-signs", title="Shortest day: signs you need rest",
         style="List reel, white text with navy outline", purpose="Reach + comments", cta="Comment",
         caption="""Today is the shortest day of the year 🌙 and a good reminder that your body isn’t meant to run at full speed all year round.

Signs your body needs rest, not more discipline:

→ Tired but wired at bedtime
→ You can’t function without coffee
→ Workouts drain you instead of energizing you
→ You’re catching every cold going
→ You crave salt or sugar all day

So many women I work with think the answer is to push harder: stricter diet, more workouts, earlier alarms. But when your stress hormones are already stretched, pushing harder usually makes things worse.

This week, try doing less on purpose:
• Swap one hard workout for a walk outside
• Get morning daylight before your phone
• Eat a proper breakfast before your coffee
• Go to bed 30 minutes earlier, even just twice this week

Which one is you? Tell me in the comments 👇""",
         tags="#wintersolstice #hormonehealth #perimenopause #restandrecover #womenshealth",
         alt="Laurel Santiago relaxing on the sofa in glasses with a list of signs your body needs rest: tired but wired, needing coffee, workouts draining you, frequent colds, cravings."),
    dict(week=2, date="Tue 22 Dec", kind="story", id="s07-calling-in-5", title="Calling in 5 women (first call)",
         purpose="Enquiries", cta="DM 2027",
         sticker="Optional: add a Link sticker to the booking page. Pin to a “2027” Highlight."),
    dict(week=2, date="Wed 23 Dec", kind="reel", id="r06-coffee", title="Living on coffee",
         style="Navy-on-blush brand boxes", purpose="Reach (mistake hook)", cta="Follow",
         caption="""Living on coffee is the fastest way to feel exhausted while always feeling wired ☕

I love my coffee. This isn’t a “quit caffeine” post. But in December, I see so many women running on coffee instead of food.

Here’s the problem. Coffee on an empty stomach gives your stress hormones an extra push. Add a skipped breakfast and a short night’s sleep, and your body ends up running on adrenaline. You feel buzzy and anxious, then you crash, then you reach for another cup.

My simple swap: eat first, coffee second.

Have a breakfast with protein (eggs, Greek yogurt, a protein smoothie), then enjoy your coffee with it or after it. Try to have your last cup before noon so it doesn’t mess with your sleep.

My clients are always surprised how much calmer their mornings feel after a week of doing this.

Follow @laurelksanti for more small changes that make a big difference to your hormones 🤍""",
         tags="#coffee #cortisol #hormonehealth #perimenopause #bloodsugar",
         alt="Laurel Santiago drinking from a gingerbread mug with the text: living on coffee is the fastest way to feel exhausted while always feeling wired. Eat first, coffee second."),
    dict(week=2, date="Thu 24 Dec", kind="story", id="s08-christmas-eve", title="Christmas Eve message",
         purpose="Familiarity", cta="None",
         sticker="No sticker. Just warmth. Optional GIF sticker (snowflake or tree)."),
    dict(week=2, date="Sat 26 Dec", kind="carousel", id="lessons-2026", title="5 hormone patterns from 2026",
         style="Brand carousel, 7 slides", purpose="Authority", cta="DM 2027",
         caption="""5 hormone patterns I saw in women again and again in 2026 🤍

This year I sat with so many women who felt tired, frustrated and unheard. Different lives, different bodies, but the same patterns kept showing up:

1. Most women aren’t eating too much. They’re eating too little, too late.
2. “It’s just your age” is never the full answer.
3. Small changes beat perfect plans.
4. Protein at breakfast changes more than people expect.
5. No two women need the same plan.

The one I see most is number 2. I can’t count how many women came to me after being told their symptoms were “just age” or “just stress”. Age is part of the story. But blood sugar, sleep, stress, nutrients and what’s showing up in your blood work are the rest of it, and those are things we can actually work on.

Thank you for trusting me with your health this year.

For 2027, I’m calling in 5 women who want to feel like themselves again. That includes your Hormone Assessment, a full blood work panel and a plan built around your body. DM me “2027” to find out more.""",
         tags="#hormonehealth #perimenopause #womenshealth #functionalnutrition #dietitian",
         alt="Seven-slide carousel of Laurel Santiago sharing five hormone patterns she saw in women in 2026, ending with a call-out for 5 women for 2027."),
    dict(week=2, date="Sun 27 Dec", kind="story", id="s09-2027-poll", title="What do you want to fix first?",
         purpose="Familiarity + research", cta="Quiz/poll",
         sticker="Add a 4-option Quiz sticker (set any answer as correct) or a slider: “Energy” / “Sleep” / “Weight” / “Mood”. Use the answers to shape January content."),
    # ---------------- WEEK 4 ----------------
    dict(week=3, date="Mon 28 Dec", kind="reel", id="r07-calling-in-5", title="Calling in 5 women for 2027",
         style="Personal Story style (white text boxes)", purpose="Enquiries", cta="DM 2027",
         caption="""I’m calling in 5 women who want to start 2027 with answers, not guesses. 🤍

If you’ve spent this year feeling tired, puffy, wired at night or just not like yourself, and you’re done trying the next diet or supplement someone recommended online, this is for you.

Here’s what you get:

✓ Your Hormone Assessment, a 1:1 virtual consultation where we go through your symptoms, cycle, sleep, stress and meals
✓ A full blood work panel, so we’re working from real data
✓ A plan built around your body, your life and your goals

I’m keeping it to 5 women so I can give each of you proper time and attention.

With my background in clinical pharmacy and nutrition, I look at the whole picture, including any medications you’re on, so nothing gets missed.

DM me “2027” and I’ll send you the details 🤍""",
         tags="#hormonetesting #perimenopause #hormonehealth #bloodwork #newyear2027",
         alt="Laurel Santiago talking to camera with text: I’m calling in 5 women who want to start 2027 with answers, not guesses. Hormone Assessment, full blood work panel and a plan. DM me 2027."),
    dict(week=3, date="Tue 29 Dec", kind="story", id="s10-lab-results", title="Lab results + testing offer",
         purpose="Enquiries", cta="DM LABS",
         sticker="Optional Countdown sticker if the offer has a deadline (e.g. ends Jan 15)."),
    dict(week=3, date="Wed 30 Dec", kind="carousel", id="resolution-mistakes", title="5 hormone mistakes to skip in 2027",
         style="Brand carousel, 7 slides", purpose="Saves + enquiries", cta="DM LABS",
         caption="""Don’t start 2027 with these 5 hormone mistakes 🚫

Every January I see the same pattern: big resolutions on the 1st, exhausted and frustrated by February. It’s not because you lack willpower. It’s because the plan was working against your hormones.

The 5 mistakes I see most:

1. Crash dieting in January → eating too little can raise stress hormones and drain your energy
2. Cutting out entire food groups → unless you need to, balance beats restriction
3. Hours of cardio and no strength training → after 40, muscle is your metabolism’s best friend
4. Ignoring sleep and stress → you can’t out-diet poor sleep
5. Guessing instead of testing → fatigue, weight gain and low mood can have very different causes

Number 5 is the big one. One woman came to me after a year of cutting carbs and cardio every day, still exhausted. Her blood work showed low iron. No diet was ever going to fix that.

That’s why I’m now offering special pricing on lab testing, including full blood work panels, alongside the Hormone Assessment. So your 2027 plan is built on real data, not guesswork.

DM me “LABS” for the details 🤍""",
         tags="#newyearsresolution #hormonehealth #perimenopause #bloodwork #womenover40",
         alt="Seven-slide carousel of Laurel Santiago listing 5 New Year hormone mistakes: crash dieting, cutting food groups, only cardio, ignoring sleep, and guessing instead of testing."),
    dict(week=3, date="Wed 30 Dec", kind="story", id="s11-how-it-works", title="How the 2027 spots work",
         purpose="Enquiries", cta="DM 2027",
         sticker="Optional Link sticker to booking. Add to the “2027” Highlight."),
    dict(week=3, date="Thu 31 Dec", kind="reel", id="r08-resolutions", title="Resolutions your hormones will love",
         style="List reel, white text with navy outline", purpose="Saves + follows", cta="Follow",
         caption="""New Year’s resolutions your hormones will actually thank you for 🥂✨

Forget “lose 20 lbs” and “no carbs”. These are the habits I’d choose for every woman over 40:

1. Protein at every meal: 25–30g to keep you full, steady and strong
2. Lift weights twice a week: muscle supports your metabolism, bones and blood sugar
3. Morning light before your phone: 10 minutes outside helps set your body clock for better sleep
4. Caffeine before noon: so it isn’t still in your system at bedtime
5. Get your blood work done: stop guessing and find out what your body actually needs

None of these are flashy. All of them work, and they add up.

My own resolution for 2027? Number 2. I’m holding myself to it, and you can too 💪

Save this for January 1st, and follow @laurelksanti for more in 2027 🤍""",
         tags="#newyearsresolutions #hormonehealth #perimenopause #strengthtraining #womenshealth",
         alt="Laurel Santiago talking to camera with a list of New Year’s resolutions for hormone health: protein at every meal, lift weights, morning light, caffeine before noon, blood work."),
    dict(week=3, date="Thu 31 Dec", kind="story", id="s12-goodbye-2026", title="Goodbye 2026",
         purpose="Familiarity", cta="Question box",
         sticker="Add a Question sticker: “My word for 2027 is…”. Reshare answers on Jan 1."),
]

if __name__ == "__main__":
    json.dump({"weeks": WEEKS, "items": ITEMS}, open(os.path.join(HERE, "calendar.json"), "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "items;", sum(i["kind"] != "story" for i in ITEMS), "posts")
