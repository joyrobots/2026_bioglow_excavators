#!/usr/bin/env python3
"""Builds the six per-kid week 11 homework sheets (HTML here, PDF in the parent folder).
Robot parts mirror ../../04_presentation/robot_game_script.md. Run: python3 build_week11.py"""
import html, os, subprocess

CSS = """
@page { size: Letter; margin: 12mm 15mm 10mm 15mm; }
:root { --ink:#1a1a1a; --accent:#1f6f3f; --soft:#e8f3ec; --line:#9aa3ab; --muted:#555; }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: "Helvetica Neue", Arial, sans-serif; color: var(--ink); font-size: 11pt; line-height: 1.3; margin: 0; }
.brand { font-size: 8.5pt; letter-spacing: .12em; text-transform: uppercase; color: var(--muted); margin-bottom: 2px; }
h1 { font-size: 20pt; margin: 0 0 2px 0; color: var(--accent); }
.sub { font-size: 11pt; color: var(--muted); margin: 0 0 5px 0; }
.meta { display: flex; margin: 4px 0 8px 0; font-weight: 600; }
.meta span { flex: 0 0 49%; border-bottom: 1.5px solid var(--ink); padding-bottom: 2px; }
.intro { background: var(--soft); border-left: 4px solid var(--accent); padding: 6px 10px; font-size: 10.5pt; margin-bottom: 8px; }
.intro b { color: var(--accent); }
h2 { font-size: 13pt; margin: 7px 0 6px 0; padding-bottom: 2px; border-bottom: 2px solid var(--accent); color: var(--accent); }
h2 small { font-weight: 400; color: var(--muted); font-size: 9.5pt; margin-left: 8px; }
.script { border: 1px solid var(--line); border-radius: 6px; padding: 9px 14px 10px; font-size: 13.5pt; line-height: 1.42; margin-bottom: 8px; break-inside: avoid; }
.script p { margin: 0 0 10px 0; }
.script p:last-child { margin-bottom: 0; }
.script h3 { font-size: 13pt; margin: 0 0 2px 0; color: var(--accent); }
.blank { display: inline-block; border-bottom: 1.5px solid var(--ink); width: 60px; height: 20px; }
.q { margin: 22px 0 0 0; }
.q .t { font-weight: 700; }
.hint { font-size: 9.5pt; color: var(--muted); font-style: italic; margin: 1px 0 3px 0; }
.lines .l { border-bottom: 1px solid var(--line); height: 40px; }
.sq { margin-top: 14px; }
.sq .st { display: flex; align-items: center; gap: 10px; font-size: 12pt; margin-left: 6px; }
.sq .st i { display: block; width: 9px; height: 9px; border-radius: 50%; background: var(--accent); }
.break { break-before: page; margin-top: 0; }
.after { margin-top: 18px; }
"""

KIDS = [
 dict(name="Jayden", row="identify",
  inno=["Did you know the Jefferson Salamander is endangered in Ontario?",
        "On cool, rainy spring nights, they walk from the forest to the pond, but Stouffville Road is in the way, and cars are a big danger to them. We visited Stouffville Road, where TRCA has studied salamanders since 2002. Tunnels were put under the road so salamanders can cross safely. Fences guide them to the tunnels, and cameras watch for animals going in. But something the experts still need to know is if salamanders are actually using the tunnels, because they could be turning back.",
        "So we decided to help. Next, Lucas will explain our design."],
  qs=["Why did your team pick this problem?", "Where did you find your information?", "Who does this problem matter to?"],
  robot=[("Missions 8 and 9",
          ["I am doing Mission 8, Tangled, and Mission 9, Research Platform, for 60 points.",
           "At the front, I have a passive attachment that scoops up to lift the research platform. On the right, I have an active arm that lifts the vine for Tangled. On the left, I have a catcher to catch the seed.",
           "Next is Noah."])]),
 dict(name="Lucas", row="design",
  inno=["What if we could use a sensor to count how many salamanders cross each year?",
        "We learned that TRCA's cameras can't always tell if a salamander turns back. We measured the real tunnel and made a sketch of it. The real tunnel is wet and has dirt in it, so our sensors have to stay dry. We decided to use an M5Stack and a ToF distance sensor looking down to track salamanders passing through. We put the sensor on top because if it is on the ground, the salamander would get scared and run away.",
        "Next, Victor will talk about how we created it."],
  qs=["What other ideas did your team think about?", "Why did you pick this idea?", "How did everyone on the team help?"],
  robot=[("Strategy",
          ["Our strategy is to group missions that are close together into one run, so we don't waste time driving.",
           "For example, Flip the Rock, Lucky Leaves and Reaching Roots are in the same area, and Tangled and the Research Platform are both at the tree.",
           "Four of our runs start from red and three start from blue, so each run starts on the side closest to its missions. We start on the red side to do the easier missions first. After Mission 15, we carry the seeds we collected over to the blue side and do the missions there.",
           "Now Victor will tell you about his missions."]),
         ("Missions 6 and 15",
          ["I am doing Mission 6, Leaf Cutter Frenzy, and Mission 15, Biocentric Architecture, for @@BLANK@@ points.",
           "I have passive attachments at the front that raise the canopy and pull the hatch. The same attachment can also push the skylight and the Leaf Cutter Frenzy.",
           "For Leaf Cutter Frenzy, I use the wide bottom to slowly push the ant. I also have a box on top to carry the seeds to the other side.",
           "Now Jayden will tell you about the tree."])]),
 dict(name="Victor", row="create",
  inno=["Imagine a salamander tunnel small enough to fit on a table.",
        "We built a tunnel replica. We took the sketch and turned it into a real model. We used a wooden base and top, a 3D printed tunnel, and clear acrylic sheets for the sides, so you can see inside. We decorated the top to look like the road. Together as a team, we screwed the bolts in to hold it together. Our tunnel is pretty accurate to the real one. The road and the tunnel match.",
        "Now Noah will tell you about the M5Stack and sensors."],
  qs=["How did you build your model?", "What was the hardest part to make?", "What makes your solution special?"],
  robot=[("Missions 1 and 2",
          ["I am doing Mission 1, Drone Survey, and Mission 2, Exploding Seeds, for 60 points.",
           "On the left, I have an active seed carrier that pulls the seeds out. A passive part helps me line up the carrier with the seed I need to grab.",
           "For Drone Survey, I have an active arm that pushes the drone up and lines it up with the lidar map.",
           "Next is Wilson."])]),
 dict(name="Noah", row="create",
  inno=["How does a tiny computer know a salamander is there?",
        "The ToF sensor is a laser that looks down and measures the distance to the floor, and it sends that number to the M5Stack. We programmed a rule using IF and THEN. IF something passes under the sensor and the distance gets shorter, THEN the screen says \"Salamander found!\" We 3D printed a model salamander to test it. As the salamander passes under the sensor, the distance number goes down and the screen shows \"Salamander found!\" It also counts every salamander that passes.",
        "Next, Wilson will tell you how we tested it and made it better."],
  qs=["How does your solution work?", "What was the hardest part to make?", "How do you know it works?"],
  robot=[("Our robot",
          ["Our robot base is called Auger. We chose a taller, smaller base so it can move around the map more easily and reach the taller missions.",
           "Next, Lucas will explain our strategy."]),
         ("Missions 11 and 12",
          ["I am working on Mission 11, Window to the Past, and Mission 12, Forest Elder, for a total of 50 points.",
           "For Window to the Past, I have a scoop on the left to catch the seed, and a passive attachment on the right to pull the window down.",
           "For Forest Elder, I have an active arm on the right that grabs the seed and ties the support around the post.",
           "Last is Kayden."])]),
 dict(name="Wilson", row="iterate",
  inno=["What happens when your invention does not work the first time?",
        "That happened to us. At first, we thought of using a motion sensor, but it looks for body heat and salamanders are cold-blooded, so it would not work. So we chose the ToF sensor, but our 3D printed salamander was a bit short and the sensor detected nothing. It also only detects a small spot, so we added more sensors. After many tests, we were able to consistently find the salamander. We also improved our design after an expert at TRCA, Dr. Ruppert, told us the tunnel are dark. Our sensors work in the dark, so they can detect the Jefferson Salamanders in the dark",
        "Now off to Kayden to tell you how we shared our project."],
  qs=["How did you test your solution?", "What did you change after testing?", "What would you do next if you had more time?"],
  robot=[("Missions 4 and 5",
          ["I am doing Mission 4, Lucky Leaves, and Mission 5, Reaching Roots, for a total of 50 points.",
           "On the left side, I have a fork that lifts two leaves or the katydid. On the right side, I have an active attachment that extends the root.",
           "Back to Lucas."])]),
 dict(name="Kayden", row="communicate",
  inno=["We shared our project with two experts at TRCA, Dr. Jonathan Ruppert and Dr. David Lawrie.",
        "We sent them letters with our questions, then we showcased our project and got some feedback. Dr. Ruppert mentioned that if a salamander moves along the side of the tunnel, the sensors may not detect it. His feedback showed us we were right to add more sensors. Also, if there are other animals, the sensor may think they are salamanders. So we tuned our ToF sensor to look for a salamander's height.",
        "By counting the salamanders that go through, we can help the experts prove if the tunnels really work, and help save salamanders' lives. So remember: the Jefferson Salamander is endangered in Ontario, and our sensors can help keep them safe. Thank you!"],
  qs=["Who did you share your idea with?", "What did you learn from them?", "How could your solution help people?"],
  robot=[("Missions 7 and 13",
          ["I am doing Mission 7, Humongous Fungus, for 20 points, and Mission 13, Keystone Species, for 30 points.",
           "I have an active claw that extends the mycelium. On the right, I have a dumper that dumps the keystone species onto the platform and raises the trees.",
           "We tried many designs for the dumper. In the end, we chose a flat piece, and it works very well."]),
         ("Testing and closing",
          ["Now for our testing. Our testing goal is for each run to work 4 out of 5 times.",
           "Sometimes the robot is not that accurate. The wheels slip, or the robot doesn't reach our target.",
           "Through testing, we find these problems and make them happen less.",
           "When the wheels slipped, we slowed the robot down. When it missed the target, we lined up against the wall first.",
           "(I count: \"1, 2, 3!\" Then our whole team says together: \"Thank you, judges!\")"])]),
]

def esc(s):
    return html.escape(s, quote=False).replace("@@BLANK@@", '<span class="blank"></span>')

def paras(ps):
    return "".join(f"<p>{esc(p)}</p>" for p in ps)

def merged(ps):
    # One flowing paragraph per card; only a short hand-off or team note stays on its own line.
    if len(ps) > 1 and (len(ps[-1]) < 60 or ps[-1].startswith("(")):
        return [" ".join(ps[:-1]), ps[-1]]
    return [" ".join(ps)]

def lines(n):
    return '<div class="lines">' + '<div class="l"></div>' * n + "</div>"

def sheet(k):
    two = k["robot"] is not None
    if two:
        title = f"My Two Scripts - {k['name']}"
        sub = "Practice talking to the judges about our project and our robot."
        intro = ('The judges will listen to <b>two talks</b>: our Innovation Project and our Robot Design. '
                 '<b>Practice both out loud</b> this week so you know your parts well.')
        card = lambda c: f'<div class="script"><h3>{esc(c[0])}</h3>{paras(merged(c[1]))}</div>'
        # A second robot card that does not fit on the front goes to the top of the back page.
        front = k["robot"][:1] if k.get("split") else k["robot"]
        back = k["robot"][1:] if k.get("split") else []
        robot = "<h2>My Robot Part</h2>" + "".join(map(card, front))
        if back:
            robot += '<h2 class="break">My Robot Part <small>keeps going from the other side</small></h2>' + "".join(map(card, back))
        tag = "The rest of your scripts are on the other side" if back else "The scripts are on the other side"
    else:
        title = f"My Script - {k['name']}"
        sub = "Practice talking to the judges about our project."
        intro = ('The judges will listen to our <b>Innovation Project</b> talk, then ask us questions. '
                 '<b>Practice out loud</b> this week so you know your part well.')
        robot = ""
        tag = "The script is on the other side"
    subqs = "".join(f'<div class="sq"><div class="st"><i></i>{esc(q)}</div>{lines(2)}</div>' for q in k["qs"])
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Week 11 Homework: {title}</title>
<style>{CSS}</style></head><body>
<div class="brand">JoyRobots Excavators &nbsp;|&nbsp; Team #65536 &nbsp;|&nbsp; Week 11 Homework</div>
<h1>{title}</h1>
<p class="sub">{sub}</p>
<div class="meta"><span>Date: </span></div>
<div class="intro">{intro}</div>
<h2>My Innovation Project Part <small>Judges call this &ldquo;{k['row']}&rdquo;</small></h2>
<div class="script">{paras(merged(k['inno']))}</div>
{robot}
<h2 class="{'after' if k.get('split') else 'break'}">My Practice and Questions <small>{tag}</small></h2>
<div class="q"><div class="t">1. Judges may ask questions like these about our Innovation Project. Write your answer to each one, then practice saying it out loud.</div>{subqs}</div>
<div class="q"><div class="t">2. Write one line you would like to add to our Innovation Project board.</div>
<div class="hint">Hint: What is the most important thing about your part? Can a judge read it in 3 seconds? Short is best.</div>{lines(2)}</div>
</body></html>
"""

here = os.path.dirname(os.path.abspath(__file__))
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for k in KIDS:
    base = f"homework_week11_{k['name'].lower()}_{k['row']}"
    src = os.path.join(here, base + ".html")
    with open(src, "w") as f:
        f.write(sheet(k))
    out = os.environ.get("OUT_DIR", os.path.dirname(here)) + "/" + base + ".pdf"
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={out}", "file://" + src], check=True, capture_output=True)
    print("wrote", out)
