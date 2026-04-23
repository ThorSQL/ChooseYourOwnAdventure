#Brian Franklin
#Choose Your Own Adventure - Bloodthirsty Barbarian Edition
#A text-based adventure where user choices and custom inputs create a unique violent story

#Main game loop - allows the player to replay the entire story
keepPlaying = "y"
while keepPlaying.lower() == "y":

    print("\nThis is a story about a bloodthirsty barbarian who has come across some invaders in his forest.")

    print("\nBut before the carnage can begin, there are a few questions for you to answer.")

    print("\nBe sure to press the enter key after typing each answer.")

    input("\nPress enter key now to begin...")  

    print()  #Empty line for cleaner output 

    #=== COLLECT CUSTOM STORY DETAILS FROM USER ===

    barbarianName = input("What is the barbarian's name? ").strip()
    while len(barbarianName) == 0:  #Validation: name cannot be blank
        barbarianName = input("The barbarian's name can't be blank. What is his name? ").strip()

    hammerName = input("What is the name of his massive, skull-crushing hammer? ").strip()
    while len(hammerName) == 0: #Validation: hammer name cannot be blank
        hammerName = input("All barbarians name their hammers. What does he call his? ").strip()

    battleCry = input("What does he scream when charging into combat? ").strip().upper()
    while len(battleCry) == 0: #Validation: battle cry cannot be blank
        battleCry = input("Come on, every barbarian needs a war cry. What is his? ").strip().upper()

    kingdomName = input("What kingdom sent these pathetic, lily-livered soldiers into his forest? ").strip()
    while len(kingdomName) == 0: #Validation: kingdom name cannot be blank
        kingdomName = input("These soldiers must be from somewhere! Which kingdom did they come from? ").strip()

    forestName = input("Finally, what is the name of this dark, ancient forest he calls home? ").strip()
    while len(forestName) == 0: #Validation: forest name cannot be blank
        forestName = input("The barbarian must have a name for the forest he lives in. What is it? ").strip()

    #=== END CUSTOM STORY DETAILS COLLECTION ===

    #=== STORY INTRO ===
    print("\n" + "="*50)
    print("THE STORY BEGINS...")
    print("="*50)

    print(f"\nDeep in the shadowed heart of {forestName} lives a monster of a man known only as {barbarianName}.")
    print(f"{barbarianName} stands taller than any warrior {kingdomName} has ever seen.")
    print(f"His weapon of choice: a colossal hammer called {hammerName}.")

    print(f"\nTonight, four civilized fools in shining chain mail have dared to set foot in HIS forest.")
    print("Their fire flickers weakly through the trees.")
    print(f"{barbarianName} crouches in the darkness, breath heavy, knuckles white around {hammerName}.")
    print("A savage grin splits his face. Fresh meat.\n")

    print(f"When {barbarianName} finally charges, the night will shatter with one sound...")
    print(f"His battle cry: {battleCry}!!!\n")

    print("The soldiers never stood a chance...")
    
    print("\nFour soldiers sit around the fire, laughing and drinking.")
    print(f"{barbarianName} grips {hammerName} tighter.")
    
    #=== FIRST DECISION: Combat Style ===
    decision1 = input("\nCharge straight in with your hammer raised, or ambush them quietly? (charge/ambush): ").lower().strip()
    while decision1 not in ["charge", "ambush"]:  #Input validation loop
        decision1 = input("What does he do? Enter 'charge' or 'ambush': ").lower().strip()

    #Combat Style: Charge vs Ambush 
    if decision1 == "charge":
        print(f"\n{barbarianName} explodes from the trees roaring {battleCry}!!!\n")
        print(f"{hammerName} arcs high above his head.")
        print("The closest soldier looks up, but too late. His skull becomes gelatinous pulp in an instant.")
        print("He drops dead before his sword leaves its sheath.")
        print("The remaining three leap to their feet.")
        print("One panicking archer yanks an arrow from his quiver and draws his bow...\n")
        #Archer is still alive in this path
    else:  #ambush path
        print(f"\n{barbarianName} moves like a shadow; silent, patient, lethal.\n")
        print("He spots the bowman first.")
        print(f"Before the man can even blink, {barbarianName} is upon him.")
        print(f"{hammerName} crashes down with a thundering crack.")
        print(f"The archer’s ribcage is caved in as {hammerName} finds its mark. Blood erupts from his mouth as he’s hurled backward into the fire.")
        print("The three remaining soldiers spin around, weapons half-drawn, eyes wide with terror.\n")
        #Archer is already dead in ambush path

    print("Three soldiers remain alive. One is bigger and well armored, clearly their leader.\n")

    #=== SECOND DECISION: Target Priority ===
    decision2 = input("Do you go for the sergeant next and try to break their morale, or finish off the two weaker grunts first? (sergeant/grunts): ").lower().strip()
    while decision2 not in ["sergeant", "grunts"]: #Input validation loop
        decision2 = input("WHO'S NEXT? Enter 'sergeant' or 'grunts': ").lower().strip()

    #=== Target: Sergeant vs Grunts ===
    if decision2 == "sergeant":
        print(f"\n{barbarianName} laughs and charges the sergeant.\n")
        print('"YOU NEXT!" he roars, voice echoing through the trees.')

        if decision1 == "charge":  #Archer still alive if we charged
            print("The panicked archer looses his arrow in desperation.")
            print(f"It whistles past {barbarianName}'s ear and buries itself in a nearby tree trunk.")
        
        print(f"{hammerName} smashes down. The sergeant’s shield is splintered.")
        print("He’s launched backward, spine snapping like a dry twig. Dead instantly.")

        if decision1 == "charge":  #Clean up remaining archer
            print(f"Demoralized, the archer fumbles for one last arrow.")
            print(f"Before he can nock another, {barbarianName} is already on top of him.")
            print(f"{hammerName} swings once. The archer’s head and shoulders simply vanish in a red spray.")
            print("The two surviving grunts scream and run away into the darkness.")
            #If ambushed, archer was already dead and grunts run away

    else:  #Kill grunts first
        print(f"\n{barbarianName} ignores the bellowing sergeant and barrels toward the two weaker men.")
        
        if decision1 == "charge":  #Archer still alive
            print("\nThe archer fires wildly!")
            print(f"{barbarianName} twists and rolls to avoid the shots. An arrow grazes his shoulder.")
            print(f"The archer fumbles for one last arrow.")
            print(f"But {barbarianName} is already there.")
            print(f"{hammerName} swings once. The archer’s head and shoulders simply vanish in a red spray.")
        
        print(f"\nNext came two more earth-shaking swings of {hammerName}.")
        print("One grunt’s head bursts like an overripe fruit.")
        print("The second is caught mid-step and folded in half, ribs punching through his back.")
        print("Both drop in mangled heaps.")
        print("The sergeant, now alone, throws down his sword and falls to his knees, begging for mercy.")

    #=== DETERMINE ENDING BASED ON CHOICES ===
    #Three possible endings depending on the combination of 2 decisions
    if decision1 == "charge" and decision2 == "sergeant":
        ending = "BERSERKER"
    elif decision1 == "ambush" and decision2 == "grunts":
        ending = "SILENT PREDATOR"
    else:
        ending = f"VENGEFUL SPIRIT OF {forestName.upper()}"

    input("\nPress enter to see your ending...")
    print("\n" + "="*50)
    print(f"ENDING: {ending}")
    print("="*50 + "\n")

    #=== STORY ENDING ===
    if ending == "BERSERKER":
        print(f"You roared {battleCry}!!! and never stopped swinging.")
        print(f"The forest became a slaughterhouse of shattered bone and spraying blood.")
        print(f"{hammerName} rose and fell until nothing moved.")
        print(f"{barbarianName} stands alone among the ruins of men.")
        print(f"He throws back his head and bellows {battleCry}!!! one final time into the night.")

    elif ending == "SILENT PREDATOR":
        print("You were death itself; silent, patient, unstoppable.")
        print("No alarms. No second chances. Just four corpses cooling in the dirt.")
        print("The sergeant died on his knees, eyes bulging in disbelief,")
        print("never understanding how the night itself killed him.")
        print("Not a single scratch mars your skin.")

    else:  #Mixed paths
        print("Half berserker. Half phantom.")
        if decision1 == "charge":
            print("You began as the storm and ended as a ghost.")
        else:
            print("You began as a ghost and ended as the storm.")
        print(f"Four soldiers of {kingdomName} entered {forestName}.")
        print("None left.")
        print(f"{hammerName} drips thick and red.")
        print(f"{barbarianName} grunts, satisfied. Good fight.\n")
        print(f"The forest of {forestName} falls silent once more…")
        print(f"{barbarianName} wipes {hammerName} clean on a dead man’s corpse,")
        print("then melts back into the shadows.")
        print("Until the next fools come.")

    #=== PLAY AGAIN? ===
    keepPlaying = input("\nDid you want to play again? Enter y or n: ").lower().strip()
    while keepPlaying not in ["y", "n"]:
        keepPlaying = input("\nInvalid Value: Enter y or n: ").lower().strip()
