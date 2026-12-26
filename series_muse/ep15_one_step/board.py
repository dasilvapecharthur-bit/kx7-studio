"""ep15 One Step : film fait avec Meta Muse. Chaque plan = 1 image de depart (muse-image-2) puis 1 clip (muse-video-2).
(nom, secondes utiles dans le film, texte dit, persos, image de depart, mouvement)"""
STYLE = ("Frame from a big-budget 3D animated feature film, vertical 9:16. Every character is a square block figure: cube head, "
 "rectangular torso, straight block arms and legs, simple printed cartoon face, real cloth and hair textures. Never realistic human anatomy. "
 "World around them is lavish: carved white limestone, global illumination, volumetric light, atmospheric depth, fine texture, soft depth of field. "
 "Whole heads and bodies kept inside the frame. No text, no letters, no logo, no watermark.")
MOVE = ("Fluid full-body animation with weight and anticipation, nobody stands still, cloth and hair react to wind. Characters keep exactly the same "
 "block proportions, face, hair and clothes from first to last frame. One continuous shot, no cut. No speech, no music, natural sound only.")
CAST = {
 "BOY": "Ilo, 10, small block figure: messy copper-red blocky hair, round freckles, big brown eyes, mustard quilted coat with one teal patch on the left elbow, long red knitted scarf, brown boots, a carved white stone slab roped on his back",
 "BOYOLD": "Ilo grown up, 40, block figure: same copper-red hair with grey temples, short beard, same freckles, long mustard coat with the same teal elbow patch, the same faded red scarf",
 "GIRL": "the girl from above, about 11, block figure: ash-white hair in one burnt braid, soot on cheeks, pale grey eyes, torn silver-blue tunic with scorched edges, cracked goggles on her forehead, bandaged hands, a huge iron hammer",
 "MASON": "the master mason, 60, tall block woman: white hair in a high bun, indigo leather apron, brass measuring chain around the neck, thick round glasses",
 "OLDMAN": "an old block man with a huge curled white moustache, patched green cloak, bent back, carrying a stone slab",
 "TOWN": "twenty different townspeople, all square block figures, every one with a different face, body size, hair and colourful clothes",
 "THING": "a colossal creature made of the night sky itself, visible only because the stars behind it go dark, dozens of impossibly long jointed limbs gripping the stairs, no face",
}
TOWNPLACE = "a sunlit white limestone town of domes, bridges and hanging gardens in a sea of golden dunes, and rising from its main square one immense winding staircase of thousands of mismatched carved steps going up through the clouds"
UP = "the narrow end of the endless white staircase in outer space, violet and teal nebula, sharp stars, the curve of the planet and a sea of clouds far below"
SHOTS = [
 ("sky", 3.7, "In my town, there's a staircase that goes into the sky.", ["TOWN"], f"Low angle from the busy square of {TOWNPLACE}, golden hour, birds circling the stairs", "Fast crane up along the staircase from the busy square into the clouds, people climbing and hauling stones"),
 ("ever", 2.6, "And every person who ever lived here...", ["TOWN"], "Tracking view beside the stairs, a line of very different block people climbing, each step carved with a different symbol", "Camera glides up past climbers who heave, laugh, stumble and push each other's stones"),
 ("onestep", 1.6, "built one step.", ["OLDMAN"], "Close view of an old man dropping his carved slab in place at the edge of the stairs, dust in sunlight", "The slab slams down, dust bursts, he falls on his bottom and throws his arms up in joy"),
 ("life", 2.4, "One life. One step.", ["TOWN"], "Split of depth: a baby block figure crawling on one step in front, a very old couple sitting on the next", "The baby bangs a tiny toy hammer, the old couple jump at each bang"),
 ("carve", 1.6, "You carve it when you're young.", ["TOWN"], "Workshop full of stone dust and sunbeams, block teenagers hammering slabs", "Chisels fly, one teenager hits his thumb and hops around on one foot"),
 ("carry", 1.9, "You carry it up when you're old.", ["OLDMAN"], "Steep side view, the old man with the slab on his back, dunes far below", "He climbs bent in two, slips one step back, grits his teeth and charges up again"),
 ("grow", 2.3, "It's been growing for a thousand years.", [], f"Very wide aerial view of {TOWNPLACE}, tiny climbers", "Time-lapse: sun and moon race across the sky, stairs grow step by step into the clouds, town spreads around"),
 ("who", 2.1, "Nobody remembers who asked for it.", ["TOWN"], "Giant worn mural in a dark temple showing small people building stairs toward a black sun, a torch lights it", "The torch moves along the mural and stops at the black sun, the torch bearer backs away"),
 ("top", 2.3, "And nobody knows what's at the top.", ["BOY"], "Over the shoulder of the boy in the square looking straight up, stairs vanish in a storm of clouds", "He leans back further and further to see the top until he falls flat on his back"),
 ("count", 2.8, "I was ten years old when the builders finished counting.", ["MASON", "TOWN"], "The master mason on a balcony surrounded by mountains of paper and an enormous abacus", "She slides the last bead, freezes, papers explode into the air, everyone turns"),
 ("onemore", 2.6, "One more step, they said. Just one.", ["MASON"], "Close-up of the mason leaning toward us, one block finger raised, sun in her glasses", "She raises one finger slowly, smiles, then points straight at the camera"),
 ("back", 1.5, "And they put it on my back.", ["BOY", "TOWN"], "The boy in the middle of the crowd, two huge men lowering a slab on his back", "The slab lands, his knees buckle, his eyes pop wide, the crowd cheers"),
 ("climb", 2.8, "So I climbed. For four days.", ["BOY"], "Side tracking shot on the bright stairs, scarf flying", "He runs up two steps at a time full of energy, then slower, then on all fours, day turns to dusk behind him"),
 ("names", 3.0, "Past names so old, the rain had eaten them.", ["BOY"], "Rainy night, lantern light on worn carvings, his hand on the stone", "His hand brushes the worn marks while climbing, rain runs down, lightning flashes on hundreds of names"),
 ("birds", 1.2, "Past the birds.", ["BOY"], "Hundreds of white cranes flying around the stairs at sunrise", "He ducks as cranes rush through the frame, one steals the bread from his hand"),
 ("clouds", 1.3, "Past the clouds.", ["BOY"], "He bursts out above a glowing sea of clouds", "He breaks through the clouds shaking off mist, camera flies back to reveal the endless stairs"),
 ("grandpa", 3.6, "Past my grandfather's step. His name was still clean.", ["BOY"], "A clean white step with a carved crane and a small dried flower, warm light", "He stops, wipes the snow off with his scarf, leaves half of his bread on it, touches his forehead to the stone"),
 ("nothing", 2.7, "And then, there was nothing left to climb.", ["BOY"], f"He stands on the very last step, {UP}", "His foot reaches for a next step, finds only emptiness, he windmills his arms and falls back on the step"),
 ("stars", 1.0, "Only stars.", ["BOY"], f"Tiny boy on {UP}, very wide", "Slow majestic orbit around the tiny figure, a comet crosses"),
 ("another", 2.7, "And right above my head... another step.", ["BOY"], "Extreme low angle, an upside view of a burnt black step hanging above his head", "He lifts his eyes, his face changes, dust falls from above on his nose, he sneezes"),
 ("second", 3.7, "A second staircase. Coming down, out of the dark.", ["BOY"], f"Huge reveal: a second staircase, black and burnt, coming down from the darkness toward the white one, {UP}", "Camera cranes up from the boy along the black stairs into complete darkness"),
 ("burned", 3.3, "It was burned. It was broken in a hundred places.", [], "Close travelling along black stairs, glowing embers in cracks, missing steps, floating rubble", "Fast glide past broken steps, pieces drift away and crumble"),
 ("girl", 2.3, "And on the last stair, there was a girl.", ["GIRL"], "The girl crouches on the last burnt stair, face half in shadow, hammer hidden behind her", "She jerks her head up, startled, slides back on her heels"),
 ("tired", 1.6, "She looked as tired as me.", ["BOY", "GIRL"], "Profile two-shot, faces one metre apart, boy on white stairs below, girl on black stairs above, nebula between", "Both pant, wipe their forehead at the same moment, then tilt their heads the same way"),
 ("building", 4.4, "I thought, they were building too. All this time, they were building down to us.", ["BOY"], "Close-up of his face lit by starlight, wonder", "Tears come, a big smile grows, he points at his stone, then at her stairs, laughing"),
 ("lift", 2.5, "So I smiled. And I lifted my stone.", ["BOY"], "Low angle, he raises the white slab over his head toward the gap", "He heaves the slab up, arms shaking, about to close the gap"),
 ("no", 3.0, "GIRL: No! Don't. Please... don't finish it.", ["GIRL", "BOY"], "She lunges down from the black stairs, hand stretched to block the slab", "She throws herself forward, both hands push against the stone, sparks of dust"),
 ("hands", 4.0, "That's when I saw her hands. She wasn't carrying a stone.", ["GIRL"], "Close-up on her bandaged block hands closing on an iron handle", "Focus slides from her scared eyes to her hands, the fingers tighten"),
 ("hammer", 1.6, "She was carrying a hammer.", ["GIRL"], "Full view of her holding the giant scarred iron hammer, black stairs behind", "She drags it out from the dark, it hits the stair, a crack runs toward us"),
 ("boythousand", 3.2, "BOY: But we've been building it... for a thousand years.", ["BOY"], "Medium shot of the boy hugging his slab, confused", "He steps back, shakes his head, looks down at the endless stairs under him"),
 ("breaking", 5.0, "We had been building it... And for a thousand years they had been breaking it.", ["GIRL"], "A line of ghostly burnt children block figures along the black stairs, each with a hammer, back through the centuries", "Camera races up the line, each one strikes and breaks a step, sparks chain into the dark"),
 ("behind", 1.6, "BOY: What's behind you?", ["BOY"], "Close-up of the boy, eyes going past us", "His eyes slowly rise, the starlight on his face goes out"),
 ("starsout", 3.3, "Behind her, the stars went out. One by one.", ["GIRL"], "The girl small in front of a sky full of stars", "Behind her the stars vanish one after another in a growing shape, she doesn't turn"),
 ("coming", 1.8, "Something was coming down the stairs.", ["THING"], "Black stairs in the dark, one gigantic jointed limb made of night gripping a stair", "The limb lands, stairs shake, a second limb lands closer, stones fall into space"),
 ("hide", 3.3, "Something so big, it was using the whole night to hide.", ["THING", "GIRL", "BOY"], "Extreme wide: two tiny children between the two stairs, the whole sky behind them is the creature", "Slow pull back, the darkness unfolds dozens of limbs around the whole frame"),
 ("jump", 3.0, "GIRL: It can't jump. It can only climb.", ["GIRL", "BOY"], "Tight two-shot, she holds his shoulders, forehead to forehead", "She shakes him, points at the gap between the stairs, then at his stone"),
 ("last", 1.6, "She looked at me one last time.", ["GIRL"], "Close-up of the girl, half smile, one tear on soot", "She pulls the goggles down over her eyes, half smiles"),
 ("ran", 3.8, "And then she turned around. And she ran back up. Straight toward it.", ["GIRL", "THING"], "Seen from behind, she runs up the black stairs with the hammer toward the darkness", "She spins, sprints upward dragging the hammer in a trail of sparks, limbs close in"),
 ("gohome", 3.4, "GIRL: Go home! Go home and never tell them!", ["GIRL"], "She looks back over her shoulder mid-run, wind and embers", "She shouts back at us without stopping and swings the hammer"),
 ("break", 2.0, "Breaking every step behind her.", ["GIRL", "THING"], "Side view, stairs exploding under her hammer, limb reaching", "She smashes step after step while running, the stairs collapse, a limb misses and falls into space"),
 ("home", 1.9, "It took me four days to get home.", ["BOY"], "He runs down the white stairs with the stone still on his back, dawn", "He tumbles down several steps, gets up, keeps running"),
 ("waiting", 1.5, "The whole town was waiting.", ["BOY", "TOWN"], "The whole square full of people staring at him, seen from behind his small back", "Everyone steps forward at once, hats off, holding their breath"),
 ("asked", 3.2, "They asked me what was up there. They asked me if we were finished.", ["BOY", "MASON", "TOWN"], "Circle of block faces leaning over the boy, sun behind them", "The faces close in, the mason kneels, he looks up at one sky, swallows"),
 ("almost", 2.6, "BOY: Almost. We're almost there.", ["BOY"], "Close-up, he forces a smile, behind him high in the blue sky one patch is a little too dark", "He smiles badly, the crowd throws hats in the air, the smile falls when they look away"),
 ("morning", 3.8, "So, in my town, every morning, somebody adds a step.", ["TOWN"], "Radiant morning, a young block woman places her step high above the clouds, the town cheers far below", "She sets the slab, dances on it, waves down"),
 ("night", 2.3, "And every night, when everyone's asleep...", ["BOYOLD"], "Blue moonlit empty square, one door opens, a grown man in the red scarf slips out", "He closes the door softly, a dog looks at him, he puts a finger on his mouth"),
 ("climbup", 1.6, "I climb up with a hammer.", ["BOYOLD"], "He climbs in the moonlight, the girl's scarred iron hammer on his shoulder", "He climbs with heavy steady steps, the hammer catches the moon"),
 ("take", 3.6, "And I take one away.", ["BOYOLD"], f"He stands on the last step, hammer raised, {UP}, one part of the sky has no stars", "He strikes, the step falls into the clouds; high above, a tiny spark answers from the dark, another hammer; then the stars around it go out"),
]
if __name__ == "__main__":
    t = sum(s[1] for s in SHOTS); print(len(SHOTS), "plans,", round(t, 1), "s")
    print("images", len(SHOTS) + 6, "x 5 =", (len(SHOTS) + 6) * 5, "| clips", sum(33 if s[1] <= 3.8 else 41 for s in SHOTS))
