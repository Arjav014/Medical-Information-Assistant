import os

FIRST_AID_DATA = {
    "animal_bites": {
        "title": "Animal Bites First Aid",
        "url": "https://medlineplus.gov/animalbites.html",
        "overview": "Animal bites from domestic pets or wild animals can cause tissue damage and pose a high risk of bacterial infection or rabies transmission. Prompt first aid and medical evaluation are essential.",
        "steps": [
            "Wash the wound immediately and thoroughly with mild soap and warm running water for at least 5 minutes to clear pathogens.",
            "Apply gentle, direct pressure with a clean, dry cloth to control minor bleeding.",
            "Apply a thin layer of over-the-counter antibiotic ointment to the wound.",
            "Cover the bite with a sterile, non-stick bandage or dressing.",
            "Elevate the injured limb if possible to help reduce swelling.",
            "Seek medical care for any bite that breaks the skin."
        ],
        "not_to_do": [
            "Do not ignore any bite that breaks the skin, even minor scratches from wild animals or unvaccinated pets.",
            "Do not apply tape or tight dressings that seal the wound completely, as some harmful bacteria thrive in anaerobic (oxygen-poor) environments.",
            "Do not try to capture the animal yourself. If it is a wild or stray animal, contact animal control immediately."
        ],
        "emergency": [
            "Severe, uncontrolled bleeding from the bite site.",
            "Deep muscle, bone, or joint exposure, or bites to the face, neck, or hands.",
            "Signs of shock (pale skin, rapid/shallow breathing, dizziness, or confusion).",
            "The bite was caused by an animal behaving erratically or suspected of having rabies."
        ],
        "contact_doctor": [
            "For any bite that breaks the skin, to evaluate the need for a tetanus booster (if not had in the past 5 years), rabies post-exposure prophylaxis, or prescription oral antibiotics.",
            "If the bite shows signs of infection (increased pain, expanding redness, swelling, warmth, or pus draining from the wound)."
        ]
    },
    "bleeding": {
        "title": "Bleeding First Aid",
        "url": "https://medlineplus.gov/bleeding.html",
        "overview": "Bleeding is the loss of blood from damaged blood vessels. Severe or uncontrolled external bleeding is a life-threatening emergency that requires immediate first aid to stop blood loss and prevent cardiovascular collapse (shock).",
        "steps": [
            "Have the injured person sit or lie down, and reassure them.",
            "Put on protective gloves if available to prevent infection transmission.",
            "Apply firm, direct pressure to the wound using a clean cloth, sterile dressing, or your gloved hand.",
            "Maintain pressure continuously for at least 5 to 10 minutes without lifting the cloth to check.",
            "If bleeding continues and seeps through the cloth, place another clean dressing on top; do not remove the first one.",
            "Elevate the injured area above the level of the heart if possible, while maintaining direct pressure.",
            "Apply a pressure bandage over the dressing. If bleeding is severe, life-threatening, and on a limb, apply a commercial tourniquet high and tight on the limb if trained."
        ],
        "not_to_do": [
            "Do not remove any deeply embedded or impaled objects from the wound, as they may be plugging blood vessels; stabilize them with bulky dressings.",
            "Do not wash a severe, deep wound, as this can disrupt clotting.",
            "Do not release pressure to check if bleeding has stopped; this restarts the bleeding process."
        ],
        "emergency": [
            "Bleeding that does not stop after 10-15 minutes of continuous direct pressure.",
            "Blood that is spurting from the wound (indicates arterial bleeding).",
            "The person shows signs of shock, becomes cold/clammy, is confused, or loses consciousness."
        ],
        "contact_doctor": [
            "For any deep cut that has gaping edges and may require stitches to heal properly.",
            "If the wound was caused by a dirty, rusty, or outdoor object and a tetanus booster is needed.",
            "If you notice signs of infection in the wound during the following days."
        ]
    },
    "burns": {
        "title": "Burns First Aid",
        "url": "https://medlineplus.gov/burns.html",
        "overview": "Burns are tissue damage resulting from heat, chemicals, electricity, sunlight, or radiation. First aid varies based on the burn's severity (first, second, or third degree). Quick cooling and dressing are vital.",
        "steps": [
            "Stop the burning process immediately: extinguish flames, remove the heat source, or brush off dry chemicals.",
            "Cool the burn immediately with cool (not cold) running tap water for 10 to 20 minutes.",
            "Remove jewelry, rings, or tight clothing gently from the burned area before swelling begins.",
            "Cover the burn loosely with a clean, sterile, non-stick bandage or clean plastic wrap to protect the skin.",
            "Give over-the-counter pain relievers (like ibuprofen or acetaminophen) if safe for the patient."
        ],
        "not_to_do": [
            "Do not apply ice, ice water, or extremely cold water to the burn, which can cause tissue damage (frostbite) and hypothermia.",
            "Do not apply butter, oil, grease, toothpaste, or ointments to a fresh burn, as they trap heat, delay cooling, and increase infection risk.",
            "Do not pop blisters or peel off burned skin, which leaves the area vulnerable to bacterial infection.",
            "Do not touch or try to remove clothing that is stuck to a severe burn."
        ],
        "emergency": [
            "Large burns (larger than the size of the patient's palm).",
            "Burns affecting the face, hands, feet, groin, buttocks, or major joints.",
            "All chemical or electrical burns.",
            "Third-degree burns: dry, leathery, white, or charred skin, which are often painless due to nerve damage.",
            "Difficulty breathing, hoarseness, or coughing after smoke inhalation."
        ],
        "contact_doctor": [
            "For second-degree burns that blister and do not heal within a week.",
            "If the burn shows signs of infection (increased redness, swelling, pus, or fever)."
        ]
    },
    "choking": {
        "title": "Choking First Aid",
        "url": "https://medlineplus.gov/choking.html",
        "overview": "Choking occurs when a foreign object blocks the airway, preventing breathing. It is an immediate life-threatening emergency requiring rapid intervention using abdominal thrusts.",
        "steps": [
            "Ask the person, 'Are you choking? Can you speak?' If they can cough or speak, encourage them to cough hard to clear the object.",
            "If they cannot speak, cough, or breathe (or make the universal choking sign of hands on throat):",
            "Stand behind the person and wrap your arms around their waist.",
            "Make a fist with one hand and place the thumb side slightly above the navel (belly button) and well below the breastbone.",
            "Grasp your fist with your other hand and press into the abdomen with quick, upward thrusts (Heimlich maneuver).",
            "Repeat abdominal thrusts until the object is expelled or the person becomes unconscious.",
            "For infants (under 1 year): Give 5 back blows followed by 5 chest thrusts, keeping the infant's head lower than the body.",
            "If the person becomes unresponsive, lower them to the floor, call 911 immediately, and begin CPR, checking the mouth for the object before giving breaths."
        ],
        "not_to_do": [
            "Do not perform abdominal thrusts if the person is coughing strongly or speaking, as this can dislodge the object and block the airway completely.",
            "Do not perform blind finger sweeps in the mouth, which can push the object deeper down the throat."
        ],
        "emergency": [
            "Call 911 immediately if the choking victim becomes unresponsive, or if breathing difficulties persist after the object is removed."
        ],
        "contact_doctor": [
            "Anyone who has received abdominal thrusts should be evaluated by a healthcare professional to ensure no internal abdominal organs were injured during the procedure."
        ]
    },
    "cuts_and_wounds": {
        "title": "Cuts and Wounds First Aid",
        "url": "https://medlineplus.gov/ency/article/000043.htm",
        "overview": "Minor cuts, scrapes, and lacerations are common injuries that break the skin. Proper cleaning, disinfection, and dressing prevent bacterial infection and minimize scarring.",
        "steps": [
            "Wash your hands with soap before touching the wound to prevent germ transmission.",
            "Apply gentle pressure with a clean cloth to stop any bleeding.",
            "Clean the wound by rinsing it under cool, running tap water for a few minutes.",
            "Clean the surrounding skin with soap, but avoid getting soap directly in the wound to prevent irritation.",
            "Use tweezers cleaned with alcohol to remove any dirt or debris if it does not wash away.",
            "Apply a thin layer of antibiotic ointment or petroleum jelly to keep the wound moist.",
            "Cover with a sterile bandage or gauze pad. Change the bandage daily or whenever it gets wet or dirty."
        ],
        "not_to_do": [
            "Do not use harsh chemicals like hydrogen peroxide, rubbing alcohol, or iodine directly on the wound, as they can damage healthy tissue and delay healing.",
            "Do not blow on the wound, which can introduce bacteria from your mouth."
        ],
        "emergency": [
            "The wound is deep, gaping, or exposes fat, muscle, or bone.",
            "Bleeding is severe or does not stop after 10 minutes of direct pressure.",
            "The wound was caused by a high-pressure impact or projectile."
        ],
        "contact_doctor": [
            "If the wound is dirty or from a rusty object and the patient hasn't had a tetanus shot in the past 5-10 years.",
            "If the wound shows signs of infection (redness, warmth, throbbing pain, swelling, or pus).",
            "If the edges of the cut are gaping and require stitches."
        ]
    },
    "electric_shock": {
        "title": "Electric Shock First Aid",
        "url": "https://medlineplus.gov/electricalinjuries.html",
        "overview": "Electrical shock occurs when an electric current passes through the body, which can cause severe burns, internal tissue damage, cardiac arrest, or death. Rescuer safety is the first priority.",
        "steps": [
            "**Safety First:** Do not touch the person if they are still in contact with the electrical current.",
            "Turn off the main power source immediately (circuit breaker or unplug device).",
            "If the power cannot be turned off, use a dry, non-conductive object (like a wooden broom handle, plastic chair, or dry rope) to push the electrical source away from the victim.",
            "Once the person is safe, check their breathing and pulse. If they are not breathing, begin CPR immediately and call 911.",
            "If they are breathing, lay them down, elevate their feet slightly, and cover them with a light blanket to treat for shock.",
            "Cover any visible electrical burns with a clean, dry, sterile dressing."
        ],
        "not_to_do": [
            "Do not approach or touch a victim of a high-voltage wire shock (such as fallen power lines) until the utility company confirms the power is off.",
            "Do not apply ice, butter, or ointments to electrical burns."
        ],
        "emergency": [
            "Call 911 immediately for all electrical shocks, even if the person seems fine, as internal organ damage or heart rhythm issues can develop hours later."
        ],
        "contact_doctor": [
            "All electrical shocks require a medical evaluation."
        ]
    },
    "eye_injuries": {
        "title": "Eye Injuries First Aid",
        "url": "https://medlineplus.gov/eyeinjuries.html",
        "overview": "Eye injuries range from simple irritation from dust to severe chemical burns or physical punctures. They require immediate, careful first aid to prevent permanent vision loss.",
        "steps": [
            "For chemical splashes: Flush the eye immediately with clean water or sterile saline solution for at least 15-20 minutes, keeping the eye open. Flush from the inner corner outward.",
            "For small particles (like sand or dust): Blink repeatedly to let tears wash it out. Flush with water if necessary.",
            "For physical blows: Apply a cold compress gently without putting pressure on the eye.",
            "For punctures or cuts: Place a protective rigid shield (like a paper cup) over the eye, securing it without touching the eyelid or eyeball, and seek emergency care."
        ],
        "not_to_do": [
            "Do not rub the eye, which can scratch the cornea or embed foreign objects.",
            "Do not attempt to remove any object that is embedded or impaled in the eyeball.",
            "Do not apply pressure or press on the injured eye.",
            "Do not use OTC eye drops or ointments unless directed by a doctor."
        ],
        "emergency": [
            "Chemical exposure, severe pain, or bleeding from the eye.",
            "Sudden vision changes, double vision, or loss of vision.",
            "An object is impaled or embedded in the eye.",
            "The eyeball is visibly cut or damaged."
        ],
        "contact_doctor": [
            "For any eye injury that does not feel completely resolved within a few hours."
        ]
    },
    "fainting": {
        "title": "Fainting First Aid",
        "url": "https://medlineplus.gov/fainting.html",
        "overview": "Fainting (syncope) is a temporary, sudden loss of consciousness caused by a temporary decrease in blood flow to the brain. It is usually brief, and the person recovers quickly.",
        "steps": [
            "If someone feels faint: Have them sit or lie down. If sitting, have them put their head between their knees.",
            "If someone has fainted: Lay them flat on their back.",
            "Elevate their legs about 12 inches (30 cm) to help restore blood flow to the brain.",
            "Loosen any tight clothing (collars, ties, belts).",
            "Check their airway and breathing. If they are not breathing, begin CPR and call 911.",
            "Place the person on their side (recovery position) if they vomit or are congested.",
            "Keep the person lying down for at least 10-15 minutes after they wake up. Do not let them stand up too quickly."
        ],
        "not_to_do": [
            "Do not splash water on the person's face or try to revive them with ammonia inhalants (smelling salts).",
            "Do not give them anything to eat or drink until they are fully conscious and alert."
        ],
        "emergency": [
            "The person does not regain consciousness within 1-2 minutes.",
            "Fainting is accompanied by chest pain, shortness of breath, confusion, or difficulty speaking.",
            "The person is pregnant, elderly, or has a history of heart disease.",
            "The person fell from a height or sustained a head injury during the faint."
        ],
        "contact_doctor": [
            "If this is the person's first fainting spell, or if they faint frequently."
        ]
    },
    "fractures": {
        "title": "Fractures First Aid",
        "url": "https://medlineplus.gov/fractures.html",
        "overview": "A fracture is a broken bone. It requires immobilization to prevent further tissue damage, blood loss, or nerve injury until professional medical care is available.",
        "steps": [
            "Stop any bleeding by applying direct pressure with a clean cloth.",
            "Do not try to move or realign the bone.",
            "Immobilize the injured area. Apply a splint (using rolled-up newspapers, wooden boards, or cardboard) to the joints above and below the broken bone. Secure the splint with bandages or tape, but not too tightly.",
            "Apply an ice pack wrapped in a towel to reduce swelling and ease pain.",
            "Elevate the injured area if possible, without causing pain.",
            "Treat the person for shock: lay them flat, elevate feet slightly (if it doesn't cause pain to the fracture), and keep them warm."
        ],
        "not_to_do": [
            "Do not push back any protruding bone in an open (compound) fracture. Cover it with a sterile dressing.",
            "Do not test the bone's strength by moving it or attempting to walk on it.",
            "Do not give the person anything to eat or drink, in case surgery is required."
        ],
        "emergency": [
            "Suspected fracture of the neck, spine, skull, pelvis, thigh, or chest.",
            "An open fracture (bone protruding through the skin).",
            "The limb is cold, pale, blue, or numb (indicating loss of blood supply).",
            "Severe pain, deformity, or inability to control bleeding."
        ],
        "contact_doctor": [
            "All suspected fractures require immediate medical evaluation and X-rays."
        ]
    },
    "head_injuries": {
        "title": "Head Injuries First Aid",
        "url": "https://medlineplus.gov/headinjuries.html",
        "overview": "Head injuries range from minor bumps on the scalp to severe traumatic brain injuries (concussions, skull fractures, or internal bleeding). All head injuries must be monitored closely for neurological changes.",
        "steps": [
            "Call 911 immediately if the injury is severe or if the person is unresponsive.",
            "Keep the person still. If you suspect a neck or spinal injury (due to the mechanism of injury), do not move the person unless they are in immediate danger.",
            "Control minor bleeding by applying direct pressure with a clean cloth (unless you suspect a skull fracture, in which case apply pressure around the wound, not directly on it).",
            "If the person is conscious, have them rest quietly. Keep their head and shoulders slightly elevated.",
            "Monitor their breathing, alertness, and pupil size."
        ],
        "not_to_do": [
            "Do not move the person's head or neck if they are unconscious or have neck pain.",
            "Do not remove a helmet if you suspect a neck injury, unless you are trained and it is blocking their airway.",
            "Do not let the person return to physical activity or sports until cleared by a doctor."
        ],
        "emergency": [
            "Loss of consciousness (even briefly).",
            "Confusion, memory loss, slurred speech, or difficulty waking up.",
            "Repeated vomiting.",
            "A severe headache that worsens, or neck pain.",
            "Fluid (clear or bloody) draining from the nose or ears.",
            "Seizures, unequal pupil sizes, or weakness in limbs."
        ],
        "contact_doctor": [
            "For any head injury followed by mild symptoms like dizziness, mild headache, or difficulty concentrating (signs of concussion)."
        ]
    },
    "heat_stroke": {
        "title": "Heat Stroke First Aid",
        "url": "https://medlineplus.gov/heatillness.html",
        "overview": "Heat stroke is a life-threatening medical emergency. It occurs when the body's temperature-regulating system fails, causing the body temperature to rise rapidly (above 103°F or 39.4°C). It is different from heat exhaustion (which is less severe and marked by heavy sweating).",
        "steps": [
            "**Call 911 immediately.**",
            "Move the person to a cool, shaded, or air-conditioned area.",
            "Cool the person rapidly using whatever methods are available:",
            "  - Immerse them in a cool bath or tub of water if safe.",
            "  - Spray or sponge them with cool water and fan them.",
            "  - Place ice packs or cool, wet towels on the neck, armpits, and groin.",
            "Monitor their breathing and consciousness."
        ],
        "not_to_do": [
            "Do not give the person fluids to drink if they are confused, vomiting, or unconscious, as they may choke.",
            "Do not use rubbing alcohol to cool the skin.",
            "Do not give aspirin or acetaminophen, as they will not reduce environmental heat illness and can cause liver/bleeding issues."
        ],
        "emergency": [
            "Heat stroke is always a 911 emergency. Signs include high body temperature (above 103°F/39.4°C), hot, red, dry (or damp) skin, rapid pulse, confusion, headache, dizziness, hallucinations, or unconsciousness."
        ],
        "contact_doctor": [
            "For heat exhaustion symptoms (heavy sweating, muscle cramps, weakness, headache, nausea) that do not improve after 30 minutes of resting in a cool place and drinking water."
        ]
    },
    "hypothermia": {
        "title": "Hypothermia First Aid",
        "url": "https://medlineplus.gov/hypothermia.html",
        "overview": "Hypothermia is a medical emergency that occurs when the body loses heat faster than it can produce it, causing a dangerously low body temperature (below 95°F or 35°C).",
        "steps": [
            "Move the person out of the cold, wind, or wet environment into a warm room or shelter.",
            "Remove wet clothing gently.",
            "Warm the center of the body first (chest, neck, groin, and head) using dry blankets, clothing, or skin-to-skin contact under blankets.",
            "If the person is alert and can swallow, give them warm, sweet, non-caffeinated, and non-alcoholic beverages to help warm the body from inside.",
            "Keep the person dry and wrapped in warm blankets, including their head and neck (leaving their face uncovered).",
            "Monitor breathing and pulse. If they stop breathing, begin CPR immediately."
        ],
        "not_to_do": [
            "Do not apply direct heat (such as hot water, heating pads, or heat lamps) to the skin, which can cause severe burns or rapid drops in blood pressure (rewarming shock).",
            "Do not rub or massage the person's limbs, as this can force cold blood back to the heart and cause cardiac arrest.",
            "Do not give alcohol or caffeine."
        ],
        "emergency": [
            "Severe hypothermia (confusion, slurred speech, shivering stops, slow shallow breathing, weak pulse, or loss of consciousness)."
        ],
        "contact_doctor": [
            "Anyone recovering from hypothermia should be evaluated by a healthcare professional."
        ]
    },
    "insect_stings": {
        "title": "Insect Stings First Aid",
        "url": "https://medlineplus.gov/insectbitesandstings.html",
        "overview": "Insect stings (from bees, wasps, hornets, or yellow jackets) cause localized pain, redness, and swelling. For individuals with severe allergies, a sting can trigger a life-threatening systemic reaction (anaphylaxis).",
        "steps": [
            "Remove the stinger immediately if it is present (e.g. bee sting). Scrape the skin gently with a flat object (like a credit card or fingernail) to remove it.",
            "Wash the sting site thoroughly with soap and water.",
            "Apply an ice pack wrapped in a cloth to the area for 10-15 minutes to reduce pain and swelling.",
            "Apply hydrocortisone cream (0.5% or 1%) or calamine lotion to relieve local itching.",
            "Give an over-the-counter antihistamine (like diphenhydramine) to help reduce itching and swelling.",
            "Monitor the person closely for at least 30 minutes for signs of a severe allergic reaction."
        ],
        "not_to_do": [
            "Do not squeeze or pinch the stinger with tweezers or fingers, as this can squeeze more venom from the venom sac into the skin.",
            "Do not scratch the sting, which increases the risk of a secondary bacterial infection."
        ],
        "emergency": [
            "Call 911 immediately if the person shows signs of anaphylaxis: difficulty breathing or wheezing, swelling of the throat/lips/tongue, dizziness, confusion, rapid pulse, hives all over the body, or fainting.",
            "If the person has a known allergy and carries an epinephrine auto-injector (EpiPen), administer it immediately as directed."
        ],
        "contact_doctor": [
            "If local swelling and redness continue to spread or worsen after 24-48 hours.",
            "If the sting site shows signs of infection (pus, warmth, increasing pain)."
        ]
    },
    "nosebleeds": {
        "title": "Nosebleeds First Aid",
        "url": "https://medlineplus.gov/noseinjuriesanddisorders.html",
        "overview": "Nosebleeds (epistaxis) are common and usually minor, caused by dry air, nose picking, or minor trauma. Simple first-aid steps can control most nosebleeds quickly.",
        "steps": [
            "Have the person sit upright and lean their head slightly forward. Leaning forward prevents blood from draining down the throat.",
            "Have the person breathe through their mouth.",
            "Pinch the soft, fleshy part of the nose just below the nasal bone using your thumb and index finger.",
            "Maintain continuous pressure for at least 10 to 15 minutes without releasing to check.",
            "Apply a cold compress or ice pack wrapped in a cloth to the bridge of the nose to help constrict blood vessels.",
            "Keep the person quiet and resting. Avoid physical activity for a few hours."
        ],
        "not_to_do": [
            "Do not lean the person's head backward. This can cause blood to run down the throat, leading to choking, gagging, or vomiting.",
            "Do not pack the nose with tissue, cotton swabs, or gauze.",
            "Do not blow or pick the nose for several hours after the bleeding stops."
        ],
        "emergency": [
            "The bleeding does not stop after 20-30 minutes of continuous pressure.",
            "The nosebleed is extremely heavy, or blood is pouring down the back of the throat.",
            "The nosebleed occurred after a serious head injury or facial trauma.",
            "The person feels dizzy, lightheaded, or has difficulty breathing."
        ],
        "contact_doctor": [
            "If you experience frequent or recurrent nosebleeds.",
            "If the nosebleeds started after beginning a new medication (like blood thinners)."
        ]
    },
    "poisoning": {
        "title": "Poisoning First Aid",
        "url": "https://medlineplus.gov/poisoning.html",
        "overview": "Poisoning occurs when a harmful substance is swallowed, inhaled, absorbed through the skin, or splashed into the eyes. Immediate action and calling Poison Control are critical.",
        "steps": [
            "**Assess the person's state:** If they are unconscious, struggling to breathe, or having seizures, call 911 immediately.",
            "If they are stable: Call the Poison Control Help Line at **1-800-222-1222** (in the U.S.) for expert advice.",
            "For swallowed poisons: Do not give anything to drink or eat unless instructed by Poison Control.",
            "For inhaled poisons: Move the person into fresh air immediately.",
            "For skin exposure: Remove contaminated clothing and rinse the skin with running water for 15-20 minutes.",
            "For eye exposure: Flush the eye gently with lukewarm water for 15-20 minutes.",
            "Keep the poison container or product label to help identify the substance for the experts."
        ],
        "not_to_do": [
            "Do not induce vomiting unless specifically instructed to do so by Poison Control or a medical professional, as corrosive poisons can cause further damage to the esophagus.",
            "Do not give syrup of ipecac."
        ],
        "emergency": [
            "Call 911 immediately if the person is unresponsive, has trouble breathing, has chest pain, or is seizing."
        ],
        "contact_doctor": [
            "Always follow the guidance of Poison Control or your doctor after exposure to a toxic substance."
        ]
    },
    "seizures": {
        "title": "Seizures First Aid",
        "url": "https://medlineplus.gov/seizures.html",
        "overview": "A seizure is a sudden, uncontrolled electrical disturbance in the brain. During a convulsive (grand mal) seizure, first aid focuses on keeping the person safe from physical injury and keeping their airway clear.",
        "steps": [
            "Keep calm and time the seizure (start to finish).",
            "Gently lower the person to the floor or ground if they are standing or falling.",
            "Clear the surrounding area of sharp, hard, or hot objects that could cause injury.",
            "Place a soft, flat object (like a folded jacket or small pillow) under their head to cushion it.",
            "Loosen tight clothing around their neck (ties, collars).",
            "Gently turn the person onto their side (recovery position) as the seizure ends or if they are drooling, to keep their airway open.",
            "Stay with the person until the seizure ends naturally and they are fully awake and alert. Speak reassuringly."
        ],
        "not_to_do": [
            "Do not hold the person down or try to restrain their movements, which can cause muscle tears or bone fractures.",
            "Do not put anything in the person's mouth (no fingers, spoons, or wooden sticks). They will not swallow their tongue, and inserting objects can damage teeth or block the airway.",
            "Do not give them water or food until they are completely alert and conscious."
        ],
        "emergency": [
            "The seizure lasts longer than 5 minutes.",
            "The person has a second seizure shortly after the first one ends.",
            "The person does not wake up or start breathing normally after the seizure stops.",
            "The seizure occurs in a pregnant woman, someone with diabetes, or someone who is injured.",
            "This is the person's first known seizure."
        ],
        "contact_doctor": [
            "If you have diagnosed epilepsy, report any changes in your seizure patterns to your neurologist."
        ]
    },
    "snake_bites": {
        "title": "Snake Bites First Aid",
        "url": "https://medlineplus.gov/animalbites.html",
        "overview": "A snakebite can be venomous (e.g., from rattlesnakes, copperheads, cottonmouths, or coral snakes) or non-venomous. All snakebites require immediate medical evaluation, and venomous bites are a critical emergency. First aid focuses on slowing the spread of venom and protecting the patient.",
        "steps": [
            "**Call 911 immediately** for any suspected venomous snakebite.",
            "Keep the person calm and completely still. Movement speeds up the circulation of venom in the body.",
            "Keep the bitten limb at or slightly below the level of the heart.",
            "Remove any tight clothing, rings, watches, or jewelry from the bitten limb, as swelling can occur rapidly and cut off circulation.",
            "Wash the bite area gently with soap and water if available.",
            "Cover the bite with a clean, dry, loose dressing.",
            "Try to remember the snake's appearance (color, pattern, shape of head) or take a photo from a safe distance to help doctors identify it."
        ],
        "not_to_do": [
            "Do not cut the wound or try to suck out the venom (with your mouth or mechanical suction devices).",
            "Do not apply a tourniquet or tight constricting band.",
            "Do not apply ice or immerse the wound in water.",
            "Do not give the person caffeine, alcohol, or pain medications (like aspirin or ibuprofen, which can thin blood).",
            "Do not try to capture or kill the snake, which poses a risk of a second bite."
        ],
        "emergency": [
            "All venomous snakebites are medical emergencies requiring antivenom at a hospital."
        ],
        "contact_doctor": [
            "For non-venomous snakebites, to clean the wound, evaluate for a tetanus booster, and monitor for infection."
        ]
    },
    "sprains": {
        "title": "Sprains First Aid",
        "url": "https://medlineplus.gov/sprainsandstrains.html",
        "overview": "A sprain is a stretch or tear of a ligament (the tough band of fibrous tissue that connects bones to other bones in a joint). Sprains commonly affect the ankles, knees, or wrists.",
        "steps": [
            "Follow the **PRICE** protocol:",
            "  - **Protect:** Protect the injured joint from further damage (e.g., using a brace, splint, or crutches).",
            "  - **Rest:** Avoid activities that cause pain or put weight on the injured joint.",
            "  - **Ice:** Apply an ice pack wrapped in a thin towel to the joint for 15-20 minutes, 4-8 times a day, for the first 48 hours to reduce swelling.",
            "  - **Compress:** Wrap the joint with an elastic bandage (like an ACE wrap) to provide support and limit swelling. Do not wrap it too tightly.",
            "  - **Elevate:** Prop the injured joint up above the level of the heart whenever possible to help drain fluid.",
            "Use over-the-counter anti-inflammatory pain relievers (like ibuprofen) if safe."
        ],
        "not_to_do": [
            "Do not apply direct heat (like hot baths, heating pads) to the joint for the first 48 hours, as heat increases swelling and inflammation.",
            "Do not force the joint to bear weight if it is extremely painful or unstable."
        ],
        "emergency": [
            "The joint is visibly deformed or dislocated.",
            "The skin over the joint is blue, cold, or numb.",
            "You heard or felt a 'pop' and have complete inability to bear weight."
        ],
        "contact_doctor": [
            "If the sprain does not show improvement after 3-5 days.",
            "If the joint remains swollen, red, or very stiff."
        ]
    },
    "strains": {
        "title": "Strains First Aid",
        "url": "https://medlineplus.gov/sprainsandstrains.html",
        "overview": "A strain is a stretch or tear of a muscle or tendon (the fibrous cord of tissue that connects muscle to bone). Strains commonly affect the back, hamstrings, or shoulders, and are often referred to as 'pulled muscles'.",
        "steps": [
            "Follow the **PRICE** protocol:",
            "  - **Protect:** Protect the injured muscle from further strain.",
            "  - **Rest:** Give the muscle time to heal; avoid the activity that caused the strain.",
            "  - **Ice:** Apply an ice pack wrapped in a towel for 15-20 minutes, several times a day, during the first 48 hours to reduce inflammation.",
            "  - **Compress:** Use an elastic bandage to compress the area gently and reduce swelling.",
            "  - **Elevate:** Elevate the injured limb if possible.",
            "After the first 48 hours, you can switch from ice to moist heat (warm baths, heating pads) to help relax and soothe the muscle.",
            "Take OTC pain relievers (acetaminophen or ibuprofen) if appropriate."
        ],
        "not_to_do": [
            "Do not return to intense exercise or heavy lifting until the muscle has fully healed, which can lead to a recurrent or more severe muscle tear.",
            "Do not apply heat in the first 48 hours."
        ],
        "emergency": [
            "The injury is accompanied by severe swelling, deformity, or severe pain.",
            "The muscle is completely ruptured (unable to move the limb or joint at all)."
        ],
        "contact_doctor": [
            "If the strain does not improve after a week of self-care.",
            "If the muscle pain is chronic or recurring."
        ]
    }
}

DATA_DIR = "data/first_aid"

def main():
    print("Starting first aid data update script...")
    os.makedirs(DATA_DIR, exist_ok=True)
    
    for filename, data in FIRST_AID_DATA.items():
        filepath = os.path.join(DATA_DIR, f"{filename}.md")
        
        # Build Markdown content
        content = f"# {data['title']}\n\n"
        content += f"**Source:** [MedlinePlus]({data['url']})\n\n"
        content += f"## Overview\n{data['overview']}\n\n"
        
        content += "## Immediate Action Steps (First Aid)\n"
        for step in data['steps']:
            content += f"- {step}\n"
        content += "\n"
        
        content += "## What NOT to Do\n"
        for item in data['not_to_do']:
            content += f"- {item}\n"
        content += "\n"
        
        content += "## When to Seek Emergency Medical Care (Call 911 / Go to ER)\n"
        for item in data['emergency']:
            content += f"- {item}\n"
        content += "\n"
        
        content += "## When to Contact a Doctor\n"
        for item in data['contact_doctor']:
            content += f"- {item}\n"
        
        # Write to file
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        
        print(f"Updated: {filepath}")
        
    print("Finished updating all first aid files.")

if __name__ == "__main__":
    main()
