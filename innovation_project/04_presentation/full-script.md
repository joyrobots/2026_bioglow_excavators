# Full Script

JoyRobots Excavators · both parts in speaking order. Built from [innovation_script.md](innovation_script.md) and [robot_game_script.md](robot_game_script.md). Edit those two files, not this one.

---

# Part 1 · Innovation Project

Team intro → Jayden → Lucas → Victor → Noah → Wilson → Kayden

---

## Team intro · Roll call

Walk in together and stand in speaking order. Under 20 seconds.

- **Jayden:** "Hi judges, my name is Jayden."
- **Lucas:** "My name is Lucas."
- **Victor:** "My name is Victor."
- **Noah:** "My name is Noah."
- **Wilson:** "My name is Wilson."
- **Kayden:** "My name is Kayden."

**All:** "We are the JoyRobots Excavators, team 65536!"

---

## 1. Jayden · Identify

Did you know the Jefferson Salamander is endangered in Ontario? On cool, rainy spring nights, they walk from the forest to the pond, but Stouffville Road is in the way, and cars are a big danger to them. We visited Stouffville Road, where TRCA has studied salamanders since 2002. Tunnels were put under the road so salamanders can cross safely. Fences guide them to the tunnels, and cameras watch for animals going in. But something the experts still need to know is if salamanders are actually using the tunnels, because they could be turning back.

So we decided to help. Next, Lucas will explain our design.

---

## 2. Lucas · Design

What if we could use a sensor to count how many salamanders cross each year? We learned that TRCA's cameras can't always tell if a salamander turns back. We measured the real tunnel and made a sketch of it. The real tunnel is wet and has dirt in it, so our sensors have to stay dry. We decided to use an M5Stack and a ToF distance sensor looking down to track salamanders passing through. We put the sensor on top because if it is on the ground, the salamander would get scared and run away.

Next, Victor will talk about how we created it.

---

## 3. Victor · Create (tunnel model)

Imagine a salamander tunnel small enough to fit on a table. We built a tunnel replica. We took the sketch and turned it into a real model. We used a wooden base and top, a 3D printed tunnel, and clear acrylic sheets for the sides, so you can see inside. We decorated the top to look like the road. Together as a team, we screwed the bolts in to hold it together. Our tunnel is pretty accurate to the real one. The road and the tunnel match.

Now Noah will tell you about the M5Stack and sensors.

---

## 4. Noah · Create (M5Stack, sensors, code)

How does a tiny computer know a salamander is there? The ToF sensor is a laser that looks down and measures the distance to the floor, and it sends that number to the M5Stack. We programmed a rule using IF and THEN. IF something passes under the sensor and the distance gets shorter, THEN the screen says "Salamander found!" We 3D printed a model salamander to test it. As the salamander passes under the sensor, the distance number goes down and the screen shows "Salamander found!" It also counts every salamander that passes.

Next, Wilson will tell you how we tested it and made it better.

---

## 5. Wilson · Iterate

What happens when your invention does not work the first time? That happened to us. At first, we thought of using a motion sensor, but it looks for body heat and salamanders are cold-blooded, so it would not work. So we chose the ToF sensor, but our 3D printed salamander was a bit short and the sensor detected nothing. It also only detects a small spot, so we added more sensors. After many tests, we were able to consistently find the salamander. We also improved our design after an expert at TRCA, Dr. Ruppert, told us the tunnel are dark. Our sensors work in the dark, so they can detect the Jefferson Salamanders in the dark

Now off to Kayden to tell you how we shared our project.

---

## 6. Kayden · Communicate

We shared our project with two experts at TRCA, Dr. Jonathan Ruppert and Dr. David Lawrie. We sent them letters with our questions, then we showcased our project and got some feedback. Dr. Ruppert mentioned that if a salamander moves along the side of the tunnel, the sensors may not detect it. His feedback showed us we were right to add more sensors. Also, if there are other animals, the sensor may think they are salamanders. So we tuned our ToF sensor to look for a salamander's height.

By counting the salamanders that go through, we can help the experts prove if the tunnels really work, and help save salamanders' lives. So remember: the Jefferson Salamander is endangered in Ontario, and our sensors can help keep them safe. Thank you!

---

# Part 2 · Robot Game

Noah → Lucas → Victor → Wilson → Lucas → Jayden → Noah → Kayden

---

## 1. Noah · Our robot

Our robot base is called Auger. We chose a taller, smaller base so it can move around the map more easily and reach the taller missions.

Next, Lucas will explain our strategy.

---

## 2. Lucas · Strategy

Our strategy is to group missions that are close together into one run, so we don't waste time driving.

For example, Flip the Rock, Lucky Leaves and Reaching Roots are in the same area, and Tangled and the Research Platform are both at the tree.

Four of our runs start from red and three start from blue, so each run starts on the side closest to its missions. We start on the red side to do the easier missions first. After Mission 15, we carry the seeds we collected over to the blue side and do the missions there.

Now Victor will tell you about his missions.

---

## 3. Victor · Missions 1 and 2

I am doing Mission 1, Drone Survey, and Mission 2, Exploding Seeds, for 60 points.

On the left, I have an active seed carrier that pulls the seeds out. A passive part helps me line up the carrier with the seed I need to grab.

For Drone Survey, I have an active arm that pushes the drone up and lines it up with the lidar map.

Next is Wilson.

---

## 4. Wilson · Missions 4 and 5

I am doing Mission 4, Lucky Leaves, and Mission 5, Reaching Roots, for a total of 50 points.

On the left side, I have a fork that lifts two leaves or the katydid. On the right side, I have an active attachment that extends the root.

Back to Lucas.

---

## 5. Lucas · Missions 6 and 15

I am doing Mission 6, Leaf Cutter Frenzy, and Mission 15, Biocentric Architecture, for ____ points.

I have passive attachments at the front that raise the canopy and pull the hatch. The same attachment can also push the skylight and the Leaf Cutter Frenzy.

For Leaf Cutter Frenzy, I use the wide bottom to slowly push the ant. I also have a box on top to carry the seeds to the other side.

Now Jayden will tell you about the tree.

---

## 6. Jayden · Missions 8 and 9

I am doing Mission 8, Tangled, and Mission 9, Research Platform, for 60 points.

At the front, I have a passive attachment that scoops up to lift the research platform. On the right, I have an active arm that lifts the vine for Tangled. On the left, I have a catcher to catch the seed.

Next is Noah.

---

## 7. Noah · Missions 11 and 12

I am working on Mission 11, Window to the Past, and Mission 12, Forest Elder, for a total of 50 points.

For Window to the Past, I have a scoop on the left to catch the seed, and a passive attachment on the right to pull the window down.

For Forest Elder, I have an active arm on the right that grabs the seed and ties the support around the post.

Last is Kayden.

---

## 8. Kayden · Missions 7 and 13, testing and closing

**Missions 7 and 13**

I am doing Mission 7, Humongous Fungus, for 20 points, and Mission 13, Keystone Species, for 30 points.

I have an active claw that extends the mycelium. On the right, I have a dumper that dumps the keystone species onto the platform and raises the trees.

We tried many designs for the dumper. In the end, we chose a flat piece, and it works very well.

**Testing**

Now for our testing. Our testing goal is for each run to work 4 out of 5 times.

Sometimes the robot is not that accurate. The wheels slip, or the robot doesn't reach our target.

Through testing, we find these problems and make them happen less.

When the wheels slipped, we slowed the robot down. When it missed the target, we lined up against the wall first.

**Closing**

Kayden counts: "1, 2, 3!"

The whole team says together: "Thank you, judges!"
