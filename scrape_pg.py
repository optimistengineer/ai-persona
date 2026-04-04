#!/usr/bin/env python3
"""Scrape all Paul Graham essays and save as markdown files."""

import os
import re
import time
import requests
from bs4 import BeautifulSoup
import html2text

BASE_URL = "https://www.paulgraham.com"
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "paul-graham-essays")

# All essay slugs scraped from the articles page
ESSAYS = [
    ("The Brand Age", "brandage.html"),
    ("The Shape of the Essay Field", "field.html"),
    ("Good Writing", "goodwriting.html"),
    ("What to Do", "do.html"),
    ("The Origins of Wokeness", "woke.html"),
    ("Writes and Write-Nots", "writes.html"),
    ("When To Do What You Love", "when.html"),
    ("Founder Mode", "foundermode.html"),
    ("The Right Kind of Stubborn", "persistence.html"),
    ("The Reddits", "reddits.html"),
    ("How to Start Google", "google.html"),
    ("The Best Essay", "best.html"),
    ("Superlinear Returns", "superlinear.html"),
    ("How to Do Great Work", "greatwork.html"),
    ("How to Get New Ideas", "getideas.html"),
    ("The Need to Read", "read.html"),
    ("What You (Want to)* Want", "want.html"),
    ("Alien Truth", "alien.html"),
    ("What I've Learned from Users", "users.html"),
    ("Heresy", "heresy.html"),
    ("Putting Ideas into Words", "words.html"),
    ("Is There Such a Thing as Good Taste?", "goodtaste.html"),
    ("Beyond Smart", "smart.html"),
    ("Weird Languages", "weird.html"),
    ("How to Work Hard", "hwh.html"),
    ("A Project of One's Own", "own.html"),
    ("Fierce Nerds", "fn.html"),
    ("Crazy New Ideas", "newideas.html"),
    ("An NFT That Saves Lives", "nft.html"),
    ("The Real Reason to End the Death Penalty", "real.html"),
    ("How People Get Rich Now", "richnow.html"),
    ("Write Simply", "simply.html"),
    ("Donate Unrestricted", "donate.html"),
    ("What I Worked On", "worked.html"),
    ("Earnestness", "earnest.html"),
    ("Billionaires Build", "ace.html"),
    ("The Airbnbs", "airbnbs.html"),
    ("How to Think for Yourself", "think.html"),
    ("Early Work", "early.html"),
    ("Modeling a Wealth Tax", "wtax.html"),
    ("The Four Quadrants of Conformism", "conformism.html"),
    ("Orthodox Privilege", "orth.html"),
    ("Coronavirus and Credibility", "cred.html"),
    ("How to Write Usefully", "useful.html"),
    ("Being a Noob", "noob.html"),
    ("Haters", "fh.html"),
    ("The Two Kinds of Moderate", "mod.html"),
    ("Fashionable Problems", "fp.html"),
    ("Having Kids", "kids.html"),
    ("The Lesson to Unlearn", "lesson.html"),
    ("Novelty and Heresy", "nov.html"),
    ("The Bus Ticket Theory of Genius", "genius.html"),
    ("General and Surprising", "sun.html"),
    ("Charisma / Power", "pow.html"),
    ("The Risk of Discovery", "disc.html"),
    ("How to Make Pittsburgh a Startup Hub", "pgh.html"),
    ("Life is Short", "vb.html"),
    ("Economic Inequality", "ineq.html"),
    ("The Refragmentation", "re.html"),
    ("Jessica Livingston", "jessica.html"),
    ("A Way to Detect Bias", "bias.html"),
    ("Write Like You Talk", "talk.html"),
    ("Default Alive or Default Dead?", "aord.html"),
    ("Why It's Safe for Founders to Be Nice", "safe.html"),
    ("Change Your Name", "name.html"),
    ("What Microsoft Is this the Altair Basic of?", "altair.html"),
    ("The Ronco Principle", "ronco.html"),
    ("What Doesn't Seem Like Work?", "work.html"),
    ("Don't Talk to Corp Dev", "corpdev.html"),
    ("Let the Other 95% of Great Programmers In", "95.html"),
    ("How to Be an Expert in a Changing World", "ecw.html"),
    ("How You Know", "know.html"),
    ("The Fatal Pinch", "pinch.html"),
    ("Mean People Fail", "mean.html"),
    ("Before the Startup", "before.html"),
    ("How to Raise Money", "fr.html"),
    ("Investor Herd Dynamics", "herd.html"),
    ("How to Convince Investors", "convince.html"),
    ("Do Things that Don't Scale", "ds.html"),
    ("Startup Investing Trends", "invtrend.html"),
    ("How to Get Startup Ideas", "startupideas.html"),
    ("The Hardware Renaissance", "hw.html"),
    ("Startup = Growth", "growth.html"),
    ("Black Swan Farming", "swan.html"),
    ("The Top of My Todo List", "todo.html"),
    ("Writing and Speaking", "speak.html"),
    ("How Y Combinator Started", "ycstart.html"),
    ("Defining Property", "property.html"),
    ("Frighteningly Ambitious Startup Ideas", "ambitious.html"),
    ("A Word to the Resourceful", "word.html"),
    ("Schlep Blindness", "schlep.html"),
    ("Snapshot: Viaweb, June 1998", "vw.html"),
    ("Why Startup Hubs Work", "hubs.html"),
    ("The Patent Pledge", "patentpledge.html"),
    ("Subject: Airbnb", "airbnb.html"),
    ("Founder Control", "control.html"),
    ("Tablets", "tablets.html"),
    ("What We Look for in Founders", "founders.html"),
    ("The New Funding Landscape", "superangels.html"),
    ("Where to See Silicon Valley", "seesv.html"),
    ("High Resolution Fundraising", "hiresfund.html"),
    ("What Happened to Yahoo", "yahoo.html"),
    ("The Future of Startup Funding", "future.html"),
    ("The Acceleration of Addictiveness", "addiction.html"),
    ("The Top Idea in Your Mind", "top.html"),
    ("How to Lose Time and Money", "selfindulgence.html"),
    ("Organic Startup Ideas", "organic.html"),
    ("Apple's Mistake", "apple.html"),
    ("What Startups Are Really Like", "really.html"),
    ("Persuade xor Discover", "discover.html"),
    ("Post-Medium Publishing", "publishing.html"),
    ("The List of N Things", "nthings.html"),
    ("The Anatomy of Determination", "determination.html"),
    ("What Kate Saw in Silicon Valley", "kate.html"),
    ("The Trouble with the Segway", "segway.html"),
    ("Ramen Profitable", "ramenprofitable.html"),
    ("Maker's Schedule, Manager's Schedule", "makersschedule.html"),
    ("A Local Revolution?", "revolution.html"),
    ("Why Twitter is a Big Deal", "twitter.html"),
    ("The Founder Visa", "foundervisa.html"),
    ("Five Founders", "5founders.html"),
    ("Relentlessly Resourceful", "relres.html"),
    ("How to Be an Angel Investor", "angelinvesting.html"),
    ("Why TV Lost", "convergence.html"),
    ("Can You Buy a Silicon Valley? Maybe.", "maybe.html"),
    ("What I've Learned from Hacker News", "hackernews.html"),
    ("Startups in 13 Sentences", "13sentences.html"),
    ("Keep Your Identity Small", "identity.html"),
    ("After Credentials", "credentials.html"),
    ("Could VC be a Casualty of the Recession?", "divergence.html"),
    ("The High-Res Society", "highres.html"),
    ("The Other Half of Artists Ship", "artistsship.html"),
    ("Why to Start a Startup in a Bad Economy", "badeconomy.html"),
    ("A Fundraising Survival Guide", "fundraising.html"),
    ("The Pooled-Risk Company Management Company", "prcmc.html"),
    ("Cities and Ambition", "cities.html"),
    ("Disconnecting Distraction", "distraction.html"),
    ("Lies We Tell Kids", "lies.html"),
    ("Be Good", "good.html"),
    ("Why There Aren't More Googles", "googles.html"),
    ("Some Heroes", "heroes.html"),
    ("How to Disagree", "disagree.html"),
    ("You Weren't Meant to Have a Boss", "boss.html"),
    ("A New Venture Animal", "ycombinator.html"),
    ("Trolls", "trolls.html"),
    ("Six Principles for Making New Things", "newthings.html"),
    ("Why to Move to a Startup Hub", "startuphubs.html"),
    ("The Future of Web Startups", "webstartups.html"),
    ("How to Do Philosophy", "philosophy.html"),
    ("News from the Front", "colleges.html"),
    ("How Not to Die", "die.html"),
    ("Holding a Program in One's Head", "head.html"),
    ("Stuff", "stuff.html"),
    ("The Equity Equation", "equity.html"),
    ("An Alternative Theory of Unions", "unions.html"),
    ("The Hacker's Guide to Investors", "guidetoinvestors.html"),
    ("Two Kinds of Judgement", "judgement.html"),
    ("Microsoft is Dead", "microsoft.html"),
    ("Why to Not Not Start a Startup", "notnot.html"),
    ("Is It Worth Being Wise?", "wisdom.html"),
    ("Learning from Founders", "foundersatwork.html"),
    ("How Art Can Be Good", "goodart.html"),
    ("The 18 Mistakes That Kill Startups", "startupmistakes.html"),
    ("A Student's Guide to Startups", "mit.html"),
    ("How to Present to Investors", "investors.html"),
    ("Copy What You Like", "copy.html"),
    ("The Island Test", "island.html"),
    ("The Power of the Marginal", "marginal.html"),
    ("Why Startups Condense in America", "america.html"),
    ("How to Be Silicon Valley", "siliconvalley.html"),
    ("The Hardest Lessons for Startups to Learn", "startuplessons.html"),
    ("See Randomness", "randomness.html"),
    ("Are Software Patents Evil?", "softwarepatents.html"),
    ("6,631,372", "6631327.html"),
    ("Why YC", "whyyc.html"),
    ("How to Do What You Love", "love.html"),
    ("Good and Bad Procrastination", "procrastination.html"),
    ("Web 2.0", "web20.html"),
    ("How to Fund a Startup", "startupfunding.html"),
    ("The Venture Capital Squeeze", "vcsqueeze.html"),
    ("Ideas for Startups", "ideas.html"),
    ("What I Did this Summer", "sfp.html"),
    ("Inequality and Risk", "inequality.html"),
    ("After the Ladder", "ladder.html"),
    ("What Business Can Learn from Open Source", "opensource.html"),
    ("Hiring is Obsolete", "hiring.html"),
    ("The Submarine", "submarine.html"),
    ("Why Smart People Have Bad Ideas", "bronze.html"),
    ("Return of the Mac", "mac.html"),
    ("Writing, Briefly", "writing44.html"),
    ("Undergraduation", "college.html"),
    ("A Unified Theory of VC Suckage", "venturecapital.html"),
    ("How to Start a Startup", "start.html"),
    ("What You'll Wish You'd Known", "hs.html"),
    ("Made in USA", "usa.html"),
    ("It's Charisma, Stupid", "charisma.html"),
    ("Bradley's Ghost", "polls.html"),
    ("A Version 1.0", "laundry.html"),
    ("What the Bubble Got Right", "bubble.html"),
    ("The Age of the Essay", "essay.html"),
    ("The Python Paradox", "pypar.html"),
    ("Great Hackers", "gh.html"),
    ("Mind the Gap", "gap.html"),
    ("How to Make Wealth", "wealth.html"),
    ("The Word Hacker", "gba.html"),
    ("What You Can't Say", "say.html"),
    ("Filters that Fight Back", "ffb.html"),
    ("Hackers and Painters", "hp.html"),
    ("If Lisp is So Great", "iflisp.html"),
    ("The Hundred-Year Language", "hundred.html"),
    ("Why Nerds are Unpopular", "nerds.html"),
    ("Better Bayesian Filtering", "better.html"),
    ("Design and Research", "desres.html"),
    ("A Plan for Spam", "spam.html"),
    ("Revenge of the Nerds", "icad.html"),
    ("Succinctness is Power", "power.html"),
    ("What Languages Fix", "fix.html"),
    ("Taste for Makers", "taste.html"),
    ("Why Arc Isn't Especially Object-Oriented", "noop.html"),
    ("What Made Lisp Different", "diff.html"),
    ("The Other Road Ahead", "road.html"),
    ("The Roots of Lisp", "rootsoflisp.html"),
    ("Five Questions about Language Design", "langdes.html"),
    ("Being Popular", "popular.html"),
    ("Java's Cover", "javacover.html"),
    ("Beating the Averages", "avg.html"),
    ("Lisp for Web-Based Applications", "lwba.html"),
    ("Programming Bottom-Up", "progbot.html"),
    ("This Year We Can End the Death Penalty in California", "prop62.html"),
]


def slugify(title: str) -> str:
    """Convert title to a safe filename."""
    s = title.lower()
    s = re.sub(r'[^\w\s-]', '', s)
    s = re.sub(r'[\s_]+', '-', s)
    s = re.sub(r'-+', '-', s)
    return s.strip('-')


def extract_essay_text(html_content: str) -> str:
    """Extract the essay body from PG's HTML pages."""
    soup = BeautifulSoup(html_content, 'html.parser')

    body = None

    # Method 1: PG's essays are typically in a <td width="435">
    for td in soup.find_all('td', attrs={'width': '435'}):
        if len(td.get_text(strip=True)) > 100:
            body = td
            break

    # Method 2: Fallback to the td with the most text content
    if not body:
        best = None
        best_len = 0
        for td in soup.find_all('td'):
            text_len = len(td.get_text(strip=True))
            if text_len > best_len:
                best_len = text_len
                best = td
        if best and best_len > 100:
            body = best

    # Method 3: Last resort - use body tag
    if not body:
        body = soup.body or soup

    # Convert to markdown using html2text
    h = html2text.HTML2Text()
    h.body_width = 0  # Don't wrap lines
    h.ignore_links = False
    h.ignore_images = True
    h.ignore_emphasis = False
    h.unicode_snob = True
    h.skip_internal_links = False

    markdown = h.handle(str(body))

    # Clean up excessive whitespace
    markdown = re.sub(r'\n{3,}', '\n\n', markdown)
    return markdown.strip()


def scrape_essay(title: str, slug: str) -> str:
    """Fetch and convert one essay to markdown."""
    url = f"{BASE_URL}/{slug}"
    headers = {"User-Agent": "pg-essay-scraper (https://github.com/optimistengineer/ai-persona)"}
    resp = requests.get(url, headers=headers, timeout=30)
    resp.raise_for_status()

    body_md = extract_essay_text(resp.text)

    # Build final markdown
    md = f"# {title}\n\n"
    md += "*Paul Graham*\n\n"
    md += f"*Source: [{url}]({url})*\n\n"
    md += "---\n\n"
    md += body_md
    md += "\n"

    return md


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    total = len(ESSAYS)
    success = 0
    failed = []

    for i, (title, slug) in enumerate(ESSAYS, 1):
        filename = slugify(title) + ".md"
        filepath = os.path.join(OUTPUT_DIR, filename)

        # Skip if already downloaded
        if os.path.exists(filepath) and os.path.getsize(filepath) > 100:
            print(f"[{i}/{total}] SKIP (exists): {title}")
            success += 1
            continue

        try:
            print(f"[{i}/{total}] Fetching: {title} ({slug})")
            md = scrape_essay(title, slug)
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(md)
            success += 1
            # Be polite - small delay between requests
            time.sleep(0.3)
        except Exception as e:
            print(f"[{i}/{total}] FAILED: {title} - {e}")
            failed.append((title, slug, str(e)))

    print(f"\n{'='*50}")
    print(f"Done! {success}/{total} essays saved to {OUTPUT_DIR}")
    if failed:
        print(f"\nFailed ({len(failed)}):")
        for title, slug, err in failed:
            print(f"  - {title} ({slug}): {err}")


if __name__ == "__main__":
    main()
