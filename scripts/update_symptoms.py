import os

SYMPTOMS_DATA = {
    "abdominal_pain": {
        "title": "Abdominal Pain",
        "url": "https://medlineplus.gov/abdominalpain.html",
        "overview": "Abdominal pain is discomfort or pain felt in the region between the chest and the groin. While it is often referred to as a 'stomach ache', the abdomen contains many vital organs including the stomach, intestines, liver, gallbladder, pancreas, and kidneys. Pain can originate from any of these organs, or it can be referred pain from other areas like the chest or pelvis.",
        "causes": [
            "Indigestion, gas, or bloating",
            "Constipation or diarrhea",
            "Gastroenteritis (stomach flu) or food poisoning",
            "Acid reflux or GERD",
            "Muscle strain in the abdominal wall",
            "Appendicitis (inflammation of the appendix)",
            "Gallstones or cholecystitis",
            "Kidney stones or urinary tract infections (UTIs)",
            "Irritable bowel syndrome (IBS) or inflammatory bowel disease (IBD)"
        ],
        "red_flags": [
            "Sudden, severe, or sharp abdominal pain",
            "Pain that radiates to the chest, neck, or shoulder",
            "Vomiting blood, or seeing blood in your stool (either bright red or black and tarry)",
            "An abdomen that is stiff, hard, or extremely tender to the touch",
            "Inability to pass stool or gas, especially when accompanied by persistent vomiting",
            "Difficulty breathing along with abdominal pain",
            "Pain accompanied by a high fever, yellowing of the skin or eyes (jaundice), or confusion"
        ],
        "when_to_see_doctor": [
            "Mild abdominal pain that lasts for a week or more",
            "Significant pain that does not improve within 24 to 48 hours",
            "Bloating or swelling of the abdomen that lasts for more than a few days",
            "A burning sensation when urinating, or frequent urination",
            "Diarrhea that lasts for more than 5 days, or unexplained weight loss"
        ],
        "self_care": [
            "Sip water, clear broths, or diluted sports drinks to stay hydrated.",
            "Avoid solid foods for the first few hours of acute discomfort.",
            "Eat small amounts of bland foods like crackers, rice, applesauce, or toast (BRAT diet) when you feel ready.",
            "Avoid dairy, caffeine, alcohol, carbonated beverages, and greasy or highly spiced foods.",
            "Do not take pain relievers like aspirin, ibuprofen, or other NSAIDs without consulting a doctor, as they can irritate the stomach."
        ]
    },
    "back_pain": {
        "title": "Back Pain",
        "url": "https://medlineplus.gov/backpain.html",
        "overview": "Back pain is one of the most common medical problems, affecting most people at some point in their lives. It can range from a dull, constant ache to a sudden, sharp sensation. Back pain can be acute (lasting a few days to a few weeks) or chronic (lasting for more than three months).",
        "causes": [
            "Muscle or ligament strain from improper lifting or sudden movements",
            "Bulging, herniated, or ruptured intervertebral discs",
            "Arthritis, particularly osteoarthritis affecting the spine",
            "Skeletal irregularities such as scoliosis (curvature of the spine)",
            "Osteoporosis, which can lead to painful compression fractures of the vertebrae",
            "Poor posture, obesity, or prolonged sitting"
        ],
        "red_flags": [
            "Back pain accompanied by fever, chills, or unexplained weight loss",
            "Sudden numbness or tingling in the groin, buttocks, or inner thighs (saddle anesthesia)",
            "New or worsening loss of bowel or bladder control",
            "Severe pain that radiates down one or both legs below the knee (sciatica) with associated leg weakness",
            "Back pain that occurs after a high-impact fall, motor vehicle accident, or major physical trauma",
            "Constant, severe back pain that worsens when lying flat or wakes you up from sleep"
        ],
        "when_to_see_doctor": [
            "Back pain that does not show improvement after a few weeks of rest and self-care",
            "Severe pain that is not relieved by rest or over-the-counter pain medications",
            "Pain accompanied by swelling, redness, or warmth on the back",
            "Pain that spreads down one or both legs, even without muscle weakness"
        ],
        "self_care": [
            "Stay active with gentle movement; avoid bed rest for more than a day or two, as inactivity can stiffen muscles.",
            "Apply cold packs or ice to the painful area for 15-20 minutes at a time during the first 48 hours to reduce inflammation.",
            "Switch to moist heat (such as a warm bath or heating pad) after the first 48 hours to relax tight muscles.",
            "Maintain good posture when sitting, standing, and lifting.",
            "Use over-the-counter pain relievers like ibuprofen or acetaminophen if safe for you to take."
        ]
    },
    "blurred_vision": {
        "title": "Blurred Vision",
        "url": "https://medlineplus.gov/refractiveerrors.html",
        "overview": "Blurred vision is the loss of sharpness of eyesight, making objects appear out of focus and hazy. It can affect one or both eyes and may develop gradually or suddenly. Blurred vision can be a minor issue resolved with glasses or a symptom of a serious underlying medical condition.",
        "causes": [
            "Refractive errors (nearsightedness, farsightedness, astigmatism, or presbyopia)",
            "Dry eye syndrome or excessive eye strain (e.g., from digital screens)",
            "Cataracts (clouding of the eye lens, common in older adults)",
            "Migraine headaches, which can cause temporary visual disturbances (aura)",
            "Corneal abrasions, infections, or inflammation",
            "Diabetic retinopathy (damage to blood vessels in the retina)"
        ],
        "red_flags": [
            "Sudden, severe onset of blurred vision or sudden loss of vision in one or both eyes",
            "Eye pain, redness, or sensitivity to light",
            "Seeing halos around lights, flashes of light, or a sudden increase in floaters (spots in vision)",
            "Blurred vision accompanied by facial drooping, weakness in the arms/legs, or difficulty speaking (signs of stroke)",
            "Blurred vision following a head injury or physical trauma to the eye",
            "A sensation of a curtain or shadow falling over your field of vision"
        ],
        "when_to_see_doctor": [
            "Gradual decline in vision sharpness or difficulty reading or seeing at night",
            "Blurred vision that does not improve after resting the eyes or blinking",
            "Blurred vision in individuals diagnosed with diabetes (requires urgent screening)",
            "Frequent headaches associated with visual activities"
        ],
        "self_care": [
            "Follow the 20-20-20 rule: every 20 minutes, look at something 20 feet away for at least 20 seconds.",
            "Ensure proper lighting when reading or working on close tasks.",
            "Use over-the-counter lubricating eye drops (artificial tears) if dry eyes are contributing to blurriness.",
            "Avoid rubbing your eyes, which can worsen irritation or scratch the cornea.",
            "Ensure eye prescriptions are up to date and clean contact lenses properly."
        ]
    },
    "body_aches": {
        "title": "Body Aches",
        "url": "https://medlineplus.gov/ency/article/003105.htm",
        "overview": "Body aches are generalized pain, soreness, or discomfort felt throughout the muscles, joints, and bones. Unlike localized pain, body aches typically affect multiple areas at once and are frequently accompanied by fatigue. They are often a sign of an active immune system response fighting off an infection.",
        "causes": [
            "Viral infections such as the influenza (flu), common cold, or COVID-19",
            "Physical overexertion, intense exercise, or muscle fatigue",
            "Chronic stress, anxiety, and mental tension",
            "Lack of sleep or poor sleep quality",
            "Fibromyalgia or chronic fatigue syndrome (CFS)",
            "Autoimmune conditions like lupus or rheumatoid arthritis",
            "Side effects of certain medications (e.g., statins or vaccinations)"
        ],
        "red_flags": [
            "Aches accompanied by a high, persistent fever that does not respond to medication",
            "Severe swelling, redness, or warmth in the joints or muscles",
            "Difficulty breathing, swallowing, or chest tightness",
            "Stiff neck, severe headache, confusion, or extreme sensitivity to light",
            "Inability to move, walk, or perform basic daily tasks",
            "Aches that develop shortly after a tick bite or are accompanied by a target-like rash"
        ],
        "when_to_see_doctor": [
            "Body aches that last for more than a week without improvement",
            "Aches that keep getting progressively worse or have no obvious cause",
            "Persistent body aches accompanied by unexplained weight loss or night sweats",
            "Muscle aches accompanied by swelling, redness, or joint pain"
        ],
        "self_care": [
            "Get plenty of rest and ensure adequate, high-quality sleep.",
            "Stay well-hydrated by drinking water, herbal teas, or broths.",
            "Take a warm bath, optionally adding Epsom salt to soothe aching muscles.",
            "Engage in gentle stretching or light walking if you are not acutely ill.",
            "Use over-the-counter pain relievers like ibuprofen or acetaminophen if safe and appropriate for you."
        ]
    },
    "chest_pain": {
        "title": "Chest Pain",
        "url": "https://medlineplus.gov/chestpain.html",
        "overview": "Chest pain is any discomfort, pressure, squeezing, or pain felt in the chest area, ranging from the neck to the upper abdomen. It is a critical symptom that should never be ignored. While many causes of chest pain are not life-threatening (such as acid reflux or muscle strain), it can be a warning sign of a serious cardiovascular or pulmonary emergency.",
        "causes": [
            "Angina (reduced blood flow to the heart muscle)",
            "Gastroesophageal reflux disease (GERD) or severe heartburn",
            "Panic attacks, high anxiety, or hyperventilation",
            "Chest wall muscle strain or costochondritis (inflammation of chest joint cartilage)",
            "Pulmonary conditions like pneumonia, pleurisy, asthma, or a blood clot in the lung (pulmonary embolism)",
            "Gallbladder or pancreas inflammation"
        ],
        "red_flags": [
            "Sudden, crushing, squeezing, or heavy pressure in the center of the chest",
            "Pain that radiates to the jaw, neck, back, shoulders, or one/both arms (especially the left arm)",
            "Chest pain accompanied by shortness of breath, sudden sweating, dizziness, lightheadedness, or nausea",
            "Pain that is triggered or worsened by physical exertion and relieved by rest",
            "Chest pain with a feeling of doom, rapid or irregular heartbeat, or fainting"
        ],
        "when_to_see_doctor": [
            "Any new, unexplained chest pain that goes away but recurs",
            "Chest pain that is consistently associated with eating or swallowing",
            "Mild chest wall tenderness that persists for several days",
            "Chest pain that worsens when breathing deeply or coughing (especially if accompanied by a mild fever)"
        ],
        "self_care": [
            "If you suspect cardiac chest pain, sit down, rest, and call emergency services immediately.",
            "Avoid strenuous physical activity or lifting until a medical evaluation is complete.",
            "If diagnosed with GERD, sit upright after eating, eat smaller meals, and avoid trigger foods (spicy, fatty, chocolate).",
            "Practice deep, slow breathing if chest pain is related to anxiety or a panic attack, but only after ruling out cardiac causes."
        ]
    },
    "chills": {
        "title": "Chills",
        "url": "https://medlineplus.gov/ency/article/003091.htm",
        "overview": "Chills refer to a feeling of coldness accompanied by shivering or shaking. They are often the first sign that your body is mounting an immune response to an infection. Shivering is a physical mechanism that increases internal muscle activity to raise body temperature, which often precedes or accompanies a fever.",
        "causes": [
            "Viral infections (such as the common cold, influenza, or COVID-19)",
            "Bacterial infections (such as a urinary tract infection, pneumonia, or strep throat)",
            "Exposure to cold outdoor or indoor environments",
            "Hypoglycemia (low blood sugar), which can cause shivering, sweating, and confusion",
            "Hypothyroidism (underactive thyroid gland)",
            "Side effects of certain medications or immunotherapy"
        ],
        "red_flags": [
            "Chills accompanied by a high fever (e.g., above 103°F or 39.4°C in adults)",
            "Stiff neck, confusion, severe headache, irritability, or extreme lethargy",
            "Shortness of breath, rapid breathing, or chest discomfort",
            "Chills in a newborn or an infant under 3 months old (any fever/chills in this age group is an emergency)",
            "Chills accompanied by severe abdominal pain, back pain, or painful urination"
        ],
        "when_to_see_doctor": [
            "Chills that do not improve after 2 to 3 days of home care",
            "Chills occurring without an obvious cause or without a fever",
            "Chills accompanied by a persistent cough, burning urination, or local swelling"
        ],
        "self_care": [
            "Dress in layers so you can easily adjust your clothing as your temperature changes.",
            "Stay hydrated by drinking warm fluids like water, herbal teas, or clear broths.",
            "Use a light blanket to stay warm. Avoid bundling up in heavy blankets, as this can trap heat and drive a fever dangerously high.",
            "Rest and monitor your body temperature with a thermometer.",
            "Consider over-the-counter fever reducers (like acetaminophen or ibuprofen) if chills are accompanied by a high or uncomfortable fever."
        ]
    },
    "constipation": {
        "title": "Constipation",
        "url": "https://medlineplus.gov/constipation.html",
        "overview": "Constipation is a common condition characterized by infrequent bowel movements (typically fewer than three times a week), difficulty passing stool, or passing hard, dry stools. It occurs when stool moves too slowly through the digestive tract, allowing the colon to absorb too much water.",
        "causes": [
            "A diet low in dietary fiber",
            "Dehydration or inadequate fluid intake",
            "Lack of regular physical activity or exercise",
            "Ignoring or delaying the urge to have a bowel movement",
            "Certain medications (e.g., opioid pain relievers, iron supplements, calcium channel blockers, antacids)",
            "Irritable bowel syndrome (IBS) or other gastrointestinal disorders",
            "Changes in lifestyle or routine, such as travel or pregnancy"
        ],
        "red_flags": [
            "Severe, constant abdominal pain or cramping",
            "Blood in your stool or bleeding from your rectum",
            "Inability to pass gas or stool at all (suspected bowel obstruction)",
            "Unexplained weight loss accompanied by constipation",
            "Constipation alternating with frequent diarrhea",
            "Constipation accompanied by vomiting or a high fever"
        ],
        "when_to_see_doctor": [
            "Constipation that is new, unusual, or lasts longer than two weeks",
            "Symptoms that do not improve after making dietary and lifestyle modifications",
            "Stools that are consistently narrow or pencil-thin",
            "Constipation in older adults that starts suddenly"
        ],
        "self_care": [
            "Gradually increase your intake of high-fiber foods, such as fresh fruits, vegetables, whole grains, and legumes.",
            "Drink plenty of water and clear fluids throughout the day.",
            "Engage in regular physical exercise, such as walking or cycling.",
            "Do not ignore the urge to have a bowel movement; establish a regular toilet routine.",
            "Consult a pharmacist or doctor before using over-the-counter laxatives or stool softeners."
        ]
    },
    "cough": {
        "title": "Cough",
        "url": "https://medlineplus.gov/cough.html",
        "overview": "A cough is a vital protective reflex that helps clear the throat and airways of irritants, excess mucus, or foreign particles. Coughs can be acute (beginning suddenly and lasting up to 3 weeks, commonly due to cold or flu) or chronic (lasting longer than 3 to 8 weeks).",
        "causes": [
            "Viral respiratory infections (colds, influenza, bronchitis, COVID-19)",
            "Post-nasal drip (excess mucus dripping down the throat from allergies or sinus infection)",
            "Asthma or reactive airway disease",
            "Gastroesophageal reflux disease (GERD)",
            "Exposure to tobacco smoke, air pollution, or chemical irritants",
            "Side effects of certain blood pressure medications, particularly ACE inhibitors"
        ],
        "red_flags": [
            "Coughing up blood or pink-tinged sputum",
            "Shortness of breath, wheezing, or difficulty breathing",
            "Chest pain, pressure, or a rapid heart rate",
            "High fever, chills, or night sweats",
            "Swelling in the legs, feet, or ankles",
            "Any cough in an infant under 4 months old, or a barking cough in children"
        ],
        "when_to_see_doctor": [
            "A cough that lasts longer than three weeks without improvement",
            "Cough that progressively worsens or changes in character",
            "Cough accompanied by unexplained weight loss or hoarseness",
            "Frequent coughing episodes that disrupt sleep or daily activities"
        ],
        "self_care": [
            "Stay well-hydrated by drinking water, warm tea, or clear broths.",
            "Use a cool-mist humidifier in your room or take a steamy shower to help loosen mucus.",
            "Suck on throat lozenges or hard candies to soothe throat tickles (do not give to children under 4).",
            "Use honey (1-2 teaspoons) to ease a cough (never give honey to infants under 1 year old).",
            "Avoid exposure to tobacco smoke, dust, and other chemical irritants."
        ]
    },
    "diarrhea": {
        "title": "Diarrhea",
        "url": "https://medlineplus.gov/diarrhea.html",
        "overview": "Diarrhea is the passage of loose, watery, or unformed stools three or more times in a single day. It is a common symptom of gastrointestinal irritation. Diarrhea can be acute (lasting a few days, typically viral or bacterial) or chronic (lasting longer than 4 weeks, often related to digestive disorders).",
        "causes": [
            "Viral infections (e.g., norovirus, rotavirus)",
            "Bacterial infections (e.g., E. coli, Salmonella, Campylobacter from contaminated food or water)",
            "Parasitic infections (e.g., Giardia)",
            "Medications, particularly antibiotics which disrupt gut flora",
            "Food intolerances or allergies (such as lactose intolerance or celiac disease)",
            "Irritable bowel syndrome (IBS) or inflammatory bowel diseases (Crohn's disease, ulcerative colitis)"
        ],
        "red_flags": [
            "Signs of severe dehydration (extreme thirst, dry mouth, little/no urination, confusion, dark urine, or dizziness)",
            "Stools that are bloody, black, or tarry",
            "Severe, constant abdominal pain or rectal pain",
            "High fever (above 102°F or 38.9°C)",
            "Diarrhea that lasts more than 2 days in adults (or more than 24 hours in infants and young children)",
            "Inability to keep fluids down due to persistent vomiting"
        ],
        "when_to_see_doctor": [
            "Diarrhea that does not improve after 48 hours of home care",
            "Recurrent or chronic diarrhea",
            "Diarrhea in older adults, pregnant women, or individuals with compromised immune systems"
        ],
        "self_care": [
            "Drink plenty of clear fluids, including water, clear broths, and oral rehydration solutions (ORS) to replace lost electrolytes.",
            "Eat small meals of bland, low-fiber foods as tolerated (e.g., bananas, white rice, applesauce, toast - the BRAT diet).",
            "Avoid dairy products, high-fat foods, high-fiber foods, and very sweet foods, which can worsen diarrhea.",
            "Avoid caffeine, alcohol, and carbonated beverages.",
            "Wash hands thoroughly and frequently to prevent spreading infectious diarrhea to others."
        ]
    },
    "dizziness": {
        "title": "Dizziness",
        "url": "https://medlineplus.gov/dizzinessandvertigo.html",
        "overview": "Dizziness is a broad term used to describe a range of sensations, including feeling lightheaded, woozy, unsteady on your feet, or experiencing vertigo. Vertigo is the specific sensation that you or your surroundings are spinning or moving when there is no actual motion. Dizziness is a common symptom that can stem from minor issues like dehydration or serious medical disorders.",
        "causes": [
            "Inner ear disturbances, such as Benign Paroxysmal Positional Vertigo (BPPV), labyrinthitis, or Meniere's disease",
            "Dehydration or overheating",
            "Sudden drop in blood pressure (orthostatic hypotension), often when standing up too quickly",
            "Hypoglycemia (low blood sugar) or anemia",
            "Anxiety, stress, or panic attacks",
            "Side effects of prescription medications (e.g., blood pressure drugs, sedatives)",
            "Migraine headaches (vestibular migraine)"
        ],
        "red_flags": [
            "Dizziness accompanied by a sudden, severe headache or a stiff neck",
            "Sudden numbness, weakness, or paralysis in the face, arms, or legs (especially on one side)",
            "Difficulty speaking, slurred speech, or trouble swallowing",
            "Double vision, blurred vision, or sudden loss of vision",
            "Chest pain, pressure, or a rapid, irregular heartbeat",
            "Fainting (loss of consciousness)",
            "Dizziness that occurs after a head injury or physical trauma"
        ],
        "when_to_see_doctor": [
            "Frequent, severe, or recurrent episodes of dizziness",
            "Dizziness that develops suddenly without an apparent cause",
            "Dizziness accompanied by hearing loss, ringing in the ears (tinnitus), or fullness in the ear",
            "Unsteadiness that makes walking difficult or increases the risk of falls"
        ],
        "self_care": [
            "Sit or lie down immediately when you feel dizzy to prevent falling.",
            "Avoid sudden changes in body position, such as standing up too quickly from a lying position.",
            "Stay hydrated by drinking plenty of water, especially in hot weather or during exercise.",
            "Avoid driving, operating machinery, or climbing ladders if you experience frequent dizziness.",
            "Limit caffeine, alcohol, tobacco, and high-salt foods, which can affect circulation and inner ear fluid balance."
        ]
    },
    "ear_pain": {
        "title": "Ear Pain",
        "url": "https://medlineplus.gov/ency/article/003046.htm",
        "overview": "Ear pain, or an earache, is discomfort felt in the outer, middle, or inner ear. It can be sharp, dull, throbbing, constant, or intermittent, and can affect one or both ears. Ear pain is very common, especially in children, and can be caused by problems within the ear itself or referred pain from nearby structures like the throat or jaw.",
        "causes": [
            "Middle ear infection (otitis media), very common in children",
            "Outer ear infection (swimmer's ear), caused by water or moisture remaining in the ear canal",
            "Sinusitis, common colds, or nasal congestion causing pressure in the Eustachian tube",
            "Temporomandibular joint (TMJ) disorders (jaw joint issues)",
            "Sore throat, tonsillitis, or tooth infections (referred pain)",
            "Barotrauma (changes in air pressure, such as during flights or diving)",
            "Earwax buildup or foreign objects stuck in the ear canal"
        ],
        "red_flags": [
            "Severe ear pain that stops suddenly (can indicate a ruptured eardrum)",
            "Ear pain accompanied by a stiff neck, high fever, chills, or confusion",
            "Swelling, redness, or tenderness behind the ear over the bone (mastoiditis)",
            "Discharge that is bloody or contains pus draining from the ear canal",
            "Sudden, severe hearing loss or extreme dizziness/vertigo",
            "Weakness or drooping in the facial muscles on the affected side"
        ],
        "when_to_see_doctor": [
            "Ear pain that does not improve within 48 to 72 hours",
            "Ear pain accompanied by a high fever, especially in children",
            "Fluid or discharge draining from the ear",
            "Ear pain that worsens when moving the jaw or pulling on the earlobe"
        ],
        "self_care": [
            "Apply a warm or cool compress (such as a damp washcloth) to the outside of the affected ear.",
            "Keep the ear dry; avoid swimming or letting water enter the ear canal during showers.",
            "Use over-the-counter pain relievers like ibuprofen or acetaminophen to manage discomfort.",
            "Rest in an upright position (propped up with pillows) to help relieve middle ear pressure.",
            "Do not insert cotton swabs, bobby pins, or any other objects into the ear canal, as this can pack wax or puncture the eardrum."
        ]
    },
    "fatigue": {
        "title": "Fatigue",
        "url": "https://medlineplus.gov/fatigue.html",
        "overview": "Fatigue is a persistent feeling of tiredness, exhaustion, or lack of energy that is not relieved by rest or sleep. It is different from simply feeling sleepy. Fatigue can affect both physical and mental capabilities, reducing motivation and concentration. It is a symptom of many lifestyle factors and medical conditions.",
        "causes": [
            "Lack of sleep, poor sleep hygiene, or sleep disorders like sleep apnea",
            "Chronic stress, anxiety, depression, or grief",
            "Poor nutrition, dehydration, or an inactive lifestyle",
            "Anemia (low red blood cell count)",
            "Thyroid disorders, such as hypothyroidism (underactive thyroid)",
            "Chronic fatigue syndrome (CFS) or fibromyalgia",
            "Autoimmune diseases, diabetes, or chronic kidney/heart disease",
            "Side effects of medications, alcohol, or substance use"
        ],
        "red_flags": [
            "Fatigue accompanied by shortness of breath, chest pain, or an irregular heartbeat",
            "Sudden, severe muscle weakness, fainting, or loss of consciousness",
            "Fatigue accompanied by unexplained weight loss, chronic low-grade fever, or night sweats",
            "Feeling extremely depressed, hopeless, or having thoughts of self-harm",
            "Fatigue accompanied by severe abdominal pain, back pain, or joint swelling"
        ],
        "when_to_see_doctor": [
            "Fatigue that lasts longer than 2 weeks despite improving sleep and lifestyle habits",
            "Fatigue accompanied by physical signs of disease (e.g., swollen lymph nodes, unexplained weight gain/loss)",
            "Fatigue that is so severe it interferes with your ability to work or perform daily functions"
        ],
        "self_care": [
            "Maintain a consistent sleep schedule: go to bed and wake up at the same time every day.",
            "Eat a balanced, nutritious diet rich in whole foods, lean proteins, and vegetables.",
            "Engage in regular, moderate physical activity, such as walking, to boost energy levels.",
            "Stay hydrated by drinking plenty of water throughout the day.",
            "Practice stress-reduction techniques, such as meditation, yoga, or deep breathing exercises."
        ]
    },
    "fever": {
        "title": "Fever",
        "url": "https://medlineplus.gov/fever.html",
        "overview": "A fever is a temporary elevation in body temperature, typically defined as 100.4°F (38°C) or higher. It is a natural defense mechanism, indicating that the immune system is actively fighting an infection. Fevers themselves are rarely dangerous unless they reach extremely high levels or occur in vulnerable populations.",
        "causes": [
            "Viral infections (such as the common cold, influenza, COVID-19, or gastroenteritis)",
            "Bacterial infections (such as strep throat, urinary tract infections, or pneumonia)",
            "Inflammatory or autoimmune conditions (such as rheumatoid arthritis)",
            "Heat exhaustion or severe sunburn",
            "Side effects of certain medications or recent immunizations",
            "Certain types of cancer"
        ],
        "red_flags": [
            "Any fever (100.4°F / 38°C or higher) in an infant under 3 months old (this is a medical emergency)",
            "Fever accompanied by a stiff neck, severe headache, confusion, or extreme sensitivity to light (signs of meningitis)",
            "Difficulty breathing, rapid breathing, or chest pain",
            "A new, unexplained skin rash that spreads rapidly",
            "A seizure (febrile seizure), which can happen in young children",
            "Fever above 104°F (40°C) that does not come down after using fever-reducing medications"
        ],
        "when_to_see_doctor": [
            "Fever that lasts longer than 3 days in adults or children",
            "Fever in children between 3 and 24 months old that is above 102°F (38.9°C)",
            "Fever accompanied by local symptoms such as severe ear pain, throat pain, or painful urination",
            "Fever that improves and then suddenly worsens or returns"
        ],
        "self_care": [
            "Drink plenty of fluids (water, broth, herbal tea, or oral rehydration solutions) to prevent dehydration.",
            "Get plenty of rest to help your body recover.",
            "Dress in lightweight, breathable clothing and use a light sheet or blanket.",
            "Take a lukewarm sponge bath to cool down. Avoid cold water or ice baths, which can cause shivering and raise core temperature.",
            "Use over-the-counter fever reducers such as acetaminophen or ibuprofen if the fever is causing discomfort. Never give aspirin to children or teenagers due to the risk of Reye's syndrome."
        ]
    },
    "frequent_urination": {
        "title": "Frequent Urination",
        "url": "https://medlineplus.gov/ency/article/003140.htm",
        "overview": "Frequent urination is the need to urinate more often than usual. It is different from urinary incontinence (accidental leakage). If frequent urination is accompanied by an abnormally large volume of urine, it is called polyuria. Frequent urination can disrupt daily activities and sleep patterns (nocturia).",
        "causes": [
            "Urinary tract infection (UTI), the most common cause",
            "Diabetes mellitus (Type 1 or Type 2), due to the body trying to flush out excess glucose",
            "Pregnancy, as the growing uterus puts pressure on the bladder",
            "Prostate enlargement (Benign Prostatic Hyperplasia / BPH) in men",
            "Use of diuretics (water pills) or consuming large amounts of caffeine or alcohol",
            "Anxiety or high stress levels",
            "Interstitial cystitis (painful bladder syndrome)"
        ],
        "red_flags": [
            "Frequent urination accompanied by a high fever, chills, or shaking",
            "Severe pain in the lower back, side (flank), or groin area",
            "Blood in your urine (hematuria), making it pink, red, or cola-colored",
            "Sudden difficulty urinating or complete inability to pass urine",
            "Discharge from the penis or vagina",
            "Frequent urination accompanied by excessive, unquenchable thirst and unexplained weight loss"
        ],
        "when_to_see_doctor": [
            "Frequent urination that starts suddenly and has no obvious cause (like increased fluid intake)",
            "Symptoms that disrupt your sleep, work, or social life",
            "Frequent urination in men, which requires a prostate check",
            "Symptoms that persist or worsen over several days"
        ],
        "self_care": [
            "Limit consumption of bladder irritants, including caffeine, alcohol, carbonated drinks, and artificial sweeteners.",
            "Avoid drinking large amounts of fluids in the hours leading up to bedtime.",
            "Practice pelvic floor muscle exercises (Kegels) to strengthen the bladder control muscles.",
            "Maintain a healthy weight to reduce pressure on the bladder.",
            "Monitor your fluid intake and urination patterns in a diary to share with your doctor."
        ]
    },
    "headache": {
        "title": "Headache",
        "url": "https://medlineplus.gov/headache.html",
        "overview": "A headache is pain or discomfort felt in the head, face, or upper neck area. Headaches are incredibly common and are classified into primary headaches (like tension, migraine, and cluster headaches, which are not caused by another medical condition) and secondary headaches (which are symptoms of an underlying issue).",
        "causes": [
            "Tension, stress, and muscle contraction in the neck and shoulders",
            "Migraines (moderate-to-severe throbbing pain, often on one side, with nausea and light sensitivity)",
            "Dehydration or skipping meals",
            "Lack of sleep or changes in sleep patterns",
            "Sinus congestion or infections",
            "Caffeine withdrawal or overuse of pain relief medications (medication overuse headache)",
            "Eye strain or incorrect eyeglasses prescription"
        ],
        "red_flags": [
            "A sudden, extremely severe headache that peaks within seconds ('thunderclap' headache)",
            "Headache accompanied by a high fever, stiff neck, confusion, seizures, or double vision",
            "Numbness, weakness, paralysis on one side of the face or body, or difficulty speaking (signs of stroke)",
            "Headache following a head injury, especially if it gets progressively worse",
            "A new headache that starts after age 50, or in individuals with a history of cancer",
            "Headache that worsens when coughing, bending over, or during physical exertion"
        ],
        "when_to_see_doctor": [
            "Headaches that occur more frequently or are more severe than your usual patterns",
            "Headaches that fail to respond to over-the-counter pain relievers",
            "Headaches that interfere with sleep, work, or daily activities",
            "Headaches that are consistently accompanied by a feeling of pressure in the eyes"
        ],
        "self_care": [
            "Rest in a quiet, dark, and cool room when a headache begins.",
            "Apply a cold compress or ice pack to your forehead or temples, or a warm compress to your neck.",
            "Ensure you drink plenty of water to stay hydrated throughout the day.",
            "Practice relaxation techniques, such as deep breathing, meditation, or progressive muscle relaxation.",
            "Use over-the-counter pain relievers (like ibuprofen or acetaminophen) in moderation. Avoid taking them more than 2-3 days a week to prevent rebound headaches."
        ]
    },
    "itching": {
        "title": "Itching",
        "url": "https://medlineplus.gov/itching.html",
        "overview": "Itching (pruritus) is an uncomfortable, irritating sensation on the skin that creates an urge to scratch. It can be localized to a specific area or generalized across the entire body. Itching is a symptom of many skin conditions, allergies, or underlying systemic health issues.",
        "causes": [
            "Dry skin (xerosis), especially common in winter or dry climates",
            "Skin conditions such as eczema, psoriasis, hives (urticaria), or contact dermatitis",
            "Insect bites, stings, or contact with irritating plants (like poison ivy)",
            "Fungal infections (such as athlete's foot or ringworm) or parasitic infections (scabies)",
            "Allergic reactions to foods, cosmetics, or medications",
            "Systemic conditions such as liver disease, kidney failure, thyroid problems, or pregnancy"
        ],
        "red_flags": [
            "Itching accompanied by jaundice (yellowing of the skin or whites of the eyes)",
            "Severe, generalized itching across the entire body without any visible rash",
            "Itching accompanied by unexplained weight loss, high fever, or drenching night sweats",
            "Itching accompanied by difficulty breathing, swelling of the throat or tongue, or hives (signs of a severe allergic reaction / anaphylaxis)",
            "Itching that leads to open sores, severe skin breakdown, or signs of secondary infection (pus, warmth, red streaks)"
        ],
        "when_to_see_doctor": [
            "Itching that lasts more than two weeks and does not improve with self-care measures",
            "Itching that is so intense it disrupts your sleep or daily activities",
            "Itching that starts suddenly and is associated with starting a new medication"
        ],
        "self_care": [
            "Apply a high-quality, fragrance-free moisturizer or barrier cream to your skin daily.",
            "Apply cool, wet compresses to the itchy areas to soothe the skin.",
            "Take a lukewarm bath; adding colloidal oatmeal can provide significant relief.",
            "Avoid scratching, which can damage the skin and introduce bacteria. Keep fingernails short and clean.",
            "Avoid harsh soaps, scented detergents, hot showers, and tight or synthetic clothing."
        ]
    },
    "joint_pain": {
        "title": "Joint Pain",
        "url": "https://medlineplus.gov/ency/article/003261.htm",
        "overview": "Joint pain refers to discomfort, soreness, or inflammation originating from any part of a joint—including cartilage, bone, ligaments, tendons, or muscles. It can range from mild irritation to severe, debilitating pain and can affect one joint (monoarticular) or multiple joints (polyarticular).",
        "causes": [
            "Osteoarthritis, the wear-and-tear arthritis common with aging",
            "Rheumatoid arthritis or lupus (autoimmune inflammatory disorders)",
            "Gout, caused by uric acid crystals accumulating in the joint (frequently the big toe)",
            "Sprains, strains, or direct injuries to the ligaments and tissues surrounding the joint",
            "Bursitis or tendinitis (inflammation of the joint's fluid sacs or tendons)",
            "Infections (such as Lyme disease, or viral infections like flu)",
            "Fibromyalgia"
        ],
        "red_flags": [
            "Joint pain accompanied by high fever, chills, or sweating",
            "A joint that is visibly deformed, dislocated, or out of place",
            "Complete inability to bear weight on the joint or use the limb",
            "Sudden, severe joint swelling, intense redness, and warmth to the touch (signs of septic arthritis, which requires emergency treatment)",
            "Joint pain following a severe injury or trauma"
        ],
        "when_to_see_doctor": [
            "Joint pain that persists for more than a few weeks without improvement",
            "Joint pain accompanied by unexplained swelling, redness, warmth, or stiffness",
            "Severe joint stiffness in the morning that lasts longer than 30 minutes",
            "Joint pain that interferes with basic daily activities"
        ],
        "self_care": [
            "Rest the affected joint and avoid activities that trigger or worsen pain.",
            "Apply ice packs wrapped in a towel to the joint for 15-20 minutes several times a day to reduce swelling.",
            "Elevate the joint above heart level when resting, if possible, to manage fluid buildup.",
            "Perform gentle range-of-motion and stretching exercises to maintain joint flexibility and prevent stiffness.",
            "Use over-the-counter anti-inflammatory pain relievers (like ibuprofen) if safe and recommended."
        ]
    },
    "loss_of_appetite": {
        "title": "Loss of Appetite",
        "url": "https://medlineplus.gov/ency/article/003111.htm",
        "overview": "Loss of appetite (anorexia as a symptom) is a reduced desire to eat. It is a common symptom that can lead to unintended weight loss and nutritional deficiencies. A temporary loss of appetite is typical during acute illnesses, but persistent loss of appetite can indicate an underlying medical condition.",
        "causes": [
            "Acute viral or bacterial infections (cold, flu, gastroenteritis)",
            "Emotional distress, stress, grief, anxiety, or depression",
            "Chronic diseases (chronic kidney disease, congestive heart failure, liver disease)",
            "Gastrointestinal disorders (GERD, peptic ulcers, irritable bowel syndrome)",
            "Underactive thyroid gland (hypothyroidism)",
            "Side effects of medications, chemotherapy, or radiation therapy",
            "Pregnancy (particularly during the first trimester)"
        ],
        "red_flags": [
            "Loss of appetite accompanied by rapid, unexplained weight loss",
            "Jaundice (yellowing of the skin or eyes) or dark urine",
            "Severe abdominal pain, persistent bloating, or abdominal swelling (ascites)",
            "Persistent vomiting, or an inability to keep any fluids down",
            "Extreme fatigue, muscle wasting, or weakness",
            "Night sweats, chronic fever, or swollen lymph nodes"
        ],
        "when_to_see_doctor": [
            "Loss of appetite that lasts for more than a week or two without improvement",
            "Loss of appetite accompanied by significant weight loss",
            "Loss of appetite in older adults, young children, or individuals with chronic illnesses"
        ],
        "self_care": [
            "Eat small, frequent meals throughout the day instead of trying to eat three large meals.",
            "Focus on nutrient-dense, high-calorie foods (such as nuts, seeds, avocados, and eggs).",
            "Drink liquids (water, smoothies, protein shakes) between meals rather than during meals, to avoid feeling full too quickly.",
            "Choose foods with appealing textures and aromas, and eat in pleasant social settings.",
            "Engage in light physical activity, such as a short walk, to help stimulate appetite."
        ]
    },
    "muscle_pain": {
        "title": "Muscle Pain",
        "url": "https://medlineplus.gov/ency/article/003178.htm",
        "overview": "Muscle pain (myalgia) is discomfort, aching, or cramping in one or more muscles. It can also involve the ligaments, tendons, and fascia (the soft tissues that connect muscles, bones, and organs). Muscle pain can range from mild soreness to severe, sharp pain, and can be localized or widespread.",
        "causes": [
            "Muscle strain, injury, or physical trauma from exercise or work",
            "Overuse of a muscle group (repetitive motions or heavy lifting)",
            "Tension, stress, and anxiety (often causing tight neck and back muscles)",
            "Viral infections (like the flu, COVID-19, or common cold)",
            "Fibromyalgia or chronic fatigue syndrome",
            "Autoimmune disorders such as polymyositis or lupus",
            "Medications, particularly cholesterol-lowering statins"
        ],
        "red_flags": [
            "Muscle pain accompanied by very dark, tea-colored urine and severe weakness (signs of rhabdomyolysis, a medical emergency)",
            "Sudden, severe muscle pain accompanied by rapid swelling, redness, or warmth",
            "Difficulty breathing, swallowing, or moving your limbs",
            "Muscle pain accompanied by a stiff neck, high fever, and sensitivity to light",
            "Severe muscle pain that starts suddenly after taking a new medication (especially statins)"
        ],
        "when_to_see_doctor": [
            "Muscle pain that lasts for more than a week without improvement",
            "Pain that is accompanied by a tick bite or a target-like rash",
            "Muscle pain accompanied by joint swelling, redness, or a fever",
            "Persistent muscle pain that does not have an obvious cause (like exercise or strain)"
        ],
        "self_care": [
            "Rest the affected muscle and avoid activities that cause pain.",
            "Apply ice packs to the area for the first 24-48 hours to reduce inflammation, then switch to heat to relax muscles.",
            "Elevate the painful muscle group above heart level, if possible, to minimize swelling.",
            "Perform gentle stretching and range-of-motion exercises once the acute pain decreases.",
            "Use over-the-counter pain relievers, such as ibuprofen or acetaminophen, if safe for you to take."
        ]
    },
    "nausea": {
        "title": "Nausea",
        "url": "https://medlineplus.gov/nauseaandvomiting.html",
        "overview": "Nausea is an unpleasant, uneasy feeling in the back of the throat and stomach, often accompanied by the urge to vomit. It is a symptom of many different conditions and can be acute or chronic.",
        "causes": [
            "Gastroenteritis (stomach flu) or food poisoning",
            "Pregnancy, particularly in the first trimester (morning sickness)",
            "Motion sickness or dizziness",
            "Acid reflux, indigestion, or GERD",
            "Migraine headaches",
            "High levels of stress, anxiety, or emotional distress",
            "Side effects of medications, chemotherapy, or general anesthesia"
        ],
        "red_flags": [
            "Nausea accompanied by a sudden, severe headache, stiff neck, or confusion",
            "Chest pain, pressure, or pain radiating to the jaw, neck, or arm (suspected heart attack)",
            "Severe, sudden abdominal pain or cramping",
            "Nausea accompanied by vomiting blood or green, bilious fluid",
            "Signs of severe dehydration (dry mouth, extreme thirst, confusion, little or no urination)"
        ],
        "when_to_see_doctor": [
            "Nausea that persists for more than a few days",
            "Nausea that prevents you from keeping any liquids down for more than 12-24 hours",
            "Nausea accompanied by unexplained weight loss"
        ],
        "self_care": [
            "Sit quietly and rest; physical activity can worsen nausea.",
            "Sip clear, cold liquids such as water, ginger ale, or peppermint tea.",
            "Eat small, frequent, and bland meals (such as crackers, toast, oatmeal, or rice).",
            "Avoid strong odors, greasy, sweet, high-fat, or heavily spiced foods.",
            "Avoid lying down immediately after eating; keep your head elevated."
        ]
    },
    "painful_urination": {
        "title": "Painful Urination",
        "url": "https://medlineplus.gov/ency/article/003145.htm",
        "overview": "Painful urination (dysuria) is any pain, discomfort, burning, or stinging sensation felt during or immediately after urination. It is a common symptom of urinary tract irritation or infection and can affect both men and women.",
        "causes": [
            "Urinary tract infection (UTI), the most common cause",
            "Sexually transmitted infections (STIs), such as chlamydia, gonorrhea, or herpes",
            "Kidney stones or bladder stones",
            "Vaginal infection or inflammation (vaginitis or yeast infection)",
            "Prostate infection or inflammation (prostatitis) in men",
            "Chemical irritation from soaps, bubble baths, or personal hygiene products",
            "Urethral stricture (narrowing of the urethra)"
        ],
        "red_flags": [
            "Painful urination accompanied by a high fever, chills, or shaking",
            "Severe, sharp pain in the lower back, side (flank pain), or groin",
            "Blood in your urine (pink, red, or dark-colored urine)",
            "Inability to pass urine, or difficulty starting to urinate",
            "Discharge from the penis or vagina",
            "Painful urination in a pregnant woman"
        ],
        "when_to_see_doctor": [
            "Any new episode of painful urination (requires medical evaluation to check for infection)",
            "Painful urination that does not resolve after a couple of days",
            "Painful urination in children or elderly adults"
        ],
        "self_care": [
            "Drink plenty of water throughout the day to help flush bacteria out of your urinary tract.",
            "Avoid bubble baths, scented soaps, and harsh hygiene products that can cause irritation.",
            "Avoid bladder irritants such as caffeine, alcohol, carbonated drinks, and spicy foods.",
            "Wear loose-fitting, breathable cotton underwear and practice good hygiene."
        ]
    },
    "runny_nose": {
        "title": "Runny Nose",
        "url": "https://medlineplus.gov/runnynose.html",
        "overview": "A runny nose (rhinorrhea) is excess nasal drainage, which can range from a thin, clear fluid to thick, colored mucus. It occurs when nasal tissues become inflamed or irritated, producing extra mucus to wash away the irritant.",
        "causes": [
            "Viral infections, such as the common cold or influenza (flu)",
            "Allergies (allergic rhinitis), triggered by pollen, dust, pet dander, or mold",
            "Sinusitis (sinus infection) or nasal congestion",
            "Exposure to cold weather or sudden temperature changes",
            "Eating hot or spicy foods (gustatory rhinitis)",
            "Overuse of over-the-counter nasal decongestant sprays (causing rebound congestion)"
        ],
        "red_flags": [
            "A clear, watery nasal discharge from only one nostril following a head injury (possible cerebrospinal fluid leak)",
            "Runny nose accompanied by a high fever, stiff neck, or severe headache",
            "Runny nose in an infant under 3 months old",
            "Nasal discharge that is foul-smelling, green/yellow, and comes from only one nostril (especially in children, indicating a foreign object stuck in the nose)"
        ],
        "when_to_see_doctor": [
            "A runny nose that lasts longer than 10 to 14 days without improvement",
            "Symptoms that worsen after they start to get better",
            "Runny nose accompanied by severe facial pain, pressure, or a persistent fever"
        ],
        "self_care": [
            "Drink plenty of fluids, such as water or warm tea, to thin mucus.",
            "Use over-the-counter saline nasal sprays or drops to irrigate and moisten nasal passages.",
            "Use a cool-mist humidifier in your room or breathe in steam from a warm shower.",
            "Gently blow your nose. Avoid blowing too hard, which can force mucus into your sinuses.",
            "Avoid known allergy triggers and environmental irritants like cigarette smoke."
        ]
    },
    "shortness_of_breath": {
        "title": "Shortness of Breath",
        "url": "https://medlineplus.gov/breathingproblems.html",
        "overview": "Shortness of breath (dyspnea) is the sensation of not being able to get enough air, or having difficulty breathing. It can feel like chest tightness, air hunger, or a feeling of suffocation. Shortness of breath can be a normal reaction to intense exercise, but unexpected or sudden shortness of breath can indicate a serious medical emergency.",
        "causes": [
            "Asthma flare-ups or reactive airway disease",
            "Chronic obstructive pulmonary disease (COPD) or emphysema",
            "Pneumonia, bronchitis, or other respiratory infections",
            "Heart failure, heart attack, or cardiovascular disease",
            "High anxiety, panic attacks, or hyperventilation",
            "Allergic reactions (anaphylaxis)",
            "Severe anemia (low iron or red blood cells)",
            "Blood clot in the lungs (pulmonary embolism)"
        ],
        "red_flags": [
            "Sudden, severe shortness of breath without a clear cause",
            "Shortness of breath accompanied by chest pain, pressure, or squeezing",
            "Shortness of breath that causes you to faint, or is accompanied by dizziness or confusion",
            "Bluish color on your lips, face, tongue, or fingernails (cyanosis)",
            "Difficulty breathing when lying flat, requiring you to prop yourself up to breathe",
            "Coughing up blood or pink, frothy sputum"
        ],
        "when_to_see_doctor": [
            "Shortness of breath that occurs with mild activity or at rest",
            "Shortness of breath that is progressively worsening over weeks or months",
            "Shortness of breath accompanied by wheezing or swelling in your feet or ankles"
        ],
        "self_care": [
            "If you experience sudden, unexplained shortness of breath, sit upright, remain calm, and seek emergency medical help immediately.",
            "Stop any physical exertion or activity.",
            "Try pursed-lip breathing: inhale slowly through your nose, purse your lips, and exhale slowly through your mouth.",
            "If you have diagnosed asthma or COPD, use your rescue inhaler as prescribed."
        ]
    },
    "skin_rash": {
        "title": "Skin Rash",
        "url": "https://medlineplus.gov/rashes.html",
        "overview": "A skin rash is a noticeable change in the texture or color of your skin. It can cause the skin to become red, swollen, bumpy, itchy, scaly, or blistered. Rashes can be localized to a small area or spread across the entire body.",
        "causes": [
            "Contact dermatitis (allergic reaction to cosmetics, soaps, plants like poison ivy, or metals)",
            "Eczema (atopic dermatitis), causing dry, red, itchy skin patches",
            "Psoriasis, causing thick, red patches covered with silvery scales",
            "Viral infections (e.g., chickenpox, shingles, measles, roseola)",
            "Fungal infections (e.g., ringworm, athlete's foot, yeast infections)",
            "Drug allergies or adverse reactions to medications",
            "Insect bites or stings"
        ],
        "red_flags": [
            "A rash that spreads rapidly over your entire body",
            "Rash accompanied by a high fever, chills, or difficulty breathing/swallowing",
            "A rash that starts to blister, especially around the eyes, mouth, or genitals",
            "A rash that is extremely painful, swollen, or looks infected (warm to the touch, weeping pus, red streaks)",
            "Purple or red spots on the skin that do not fade when you press on them (petechiae)"
        ],
        "when_to_see_doctor": [
            "A rash that does not show improvement after several days of self-care",
            "A rash that is spreading or getting progressively worse",
            "A rash that is so itchy or painful it disrupts your sleep or daily life"
        ],
        "self_care": [
            "Keep the affected skin clean and dry. Wash gently with mild, unscented soap and lukewarm water.",
            "Apply cool, damp compresses to the rash to reduce itching and inflammation.",
            "Use over-the-counter hydrocortisone cream (0.5% - 1%) or calamine lotion to ease itching.",
            "Avoid scratching, which can damage skin barrier and cause secondary bacterial infection.",
            "Avoid harsh cosmetics, scented detergents, and tight clothing made of synthetic materials."
        ]
    },
    "sore_throat": {
        "title": "Sore Throat",
        "url": "https://medlineplus.gov/sorethroat.html",
        "overview": "A sore throat is pain, scratchiness, or irritation in the throat, which often worsens when you swallow. It is a very common symptom, particularly of viral infections, but can also be caused by bacterial infections or environmental irritants.",
        "causes": [
            "Viral infections, such as the common cold, influenza (flu), or mononucleosis",
            "Bacterial infections, most notably strep throat (caused by Streptococcus bacteria)",
            "Allergies (allergic rhinitis), due to post-nasal drip irritating the throat",
            "Dry indoor air or mouth breathing",
            "Environmental irritants, such as tobacco smoke, pollution, or chemical fumes",
            "Gastroesophageal reflux disease (GERD), where stomach acid rises into the throat"
        ],
        "red_flags": [
            "Difficulty breathing, shortness of breath, or a high-pitched breathing sound (stridor)",
            "Difficulty swallowing to the point where you cannot swallow fluids or your own saliva (drooling)",
            "Inability to open your mouth fully (trismus) or a stiff neck",
            "Sore throat accompanied by a high fever, joint pain, or a new rash",
            "Blood in your saliva or phlegm",
            "Sore throat in an infant or young child who is unusually irritable or lethargic"
        ],
        "when_to_see_doctor": [
            "A sore throat that lasts longer than a week without improvement",
            "Sore throat accompanied by a fever, swollen tonsils with white patches, or swollen lymph nodes",
            "Frequent, recurrent sore throats",
            "Hoarseness or voice changes that last longer than two weeks"
        ],
        "self_care": [
            "Gargle with warm salt water (1/2 teaspoon of salt in a glass of warm water) several times a day.",
            "Drink plenty of warm liquids (like broth, decaffeinated tea with honey) or eat cold fluids (like popsicles) to soothe the throat. Note: Do not give honey to children under 1 year.",
            "Use a cool-mist humidifier or breathe in steam from a warm shower to keep throat moist.",
            "Suck on throat lozenges or hard candies (avoid giving to children under 4).",
            "Rest your voice and get plenty of sleep."
        ]
    },
    "swelling": {
        "title": "Swelling",
        "url": "https://medlineplus.gov/edema.html",
        "overview": "Swelling (edema) is the enlargement of organs, skin, or other body parts, typically caused by an accumulation of fluid in the body's tissues or due to inflammation from an injury or disease. It can be localized to a specific area (like an ankle) or generalized across the body.",
        "causes": [
            "Fluid retention (edema) associated with heart, kidney, or liver disease",
            "Chronic venous insufficiency (weak veins in the legs)",
            "Physical trauma or injury (such as a sprain, strain, or fracture)",
            "Inflammatory joint diseases (like arthritis or gout)",
            "Infections (cellulitis or abscesses)",
            "Allergic reactions or insect bites",
            "Prolonged sitting or standing, or pregnancy"
        ],
        "red_flags": [
            "Sudden swelling of the face, lips, tongue, or throat, especially with difficulty breathing (signs of anaphylaxis)",
            "Swelling in the legs or feet accompanied by shortness of breath, chest pain, or difficulty breathing when lying down",
            "Sudden, unexplained swelling in only one leg, especially if accompanied by pain, warmth, or redness (signs of deep vein thrombosis / DVT)",
            "Swelling in a pregnant woman that starts suddenly, particularly in the hands and face, accompanied by a headache (signs of preeclampsia)"
        ],
        "when_to_see_doctor": [
            "Swelling that is new, worsening, or does not improve after a few days of self-care",
            "Swelling that leaves an indentation when pressed with a finger (pitting edema)",
            "Swelling accompanied by signs of local infection (redness, warmth, or drainage)"
        ],
        "self_care": [
            "Elevate the swollen limb above the level of your heart whenever you are resting.",
            "Reduce your intake of dietary sodium (salt), which can encourage fluid retention.",
            "Avoid sitting or standing in one position for long periods of time; take regular breaks to walk.",
            "Perform gentle movement or leg exercises to help pump fluid back toward your heart.",
            "Wear compression stockings if recommended by a healthcare provider."
        ]
    },
    "toothache": {
        "title": "Toothache",
        "url": "https://medlineplus.gov/ency/article/003067.htm",
        "overview": "A toothache is pain or soreness in or around a tooth. The pain can be sharp, throbbing, constant, or triggered by chewing, hot or cold food and drinks, or sweet substances. Toothaches indicate irritation to the nerves in the tooth's root or surrounding gums.",
        "causes": [
            "Tooth decay (cavities), the most common cause",
            "Tooth abscess (a bacterial infection inside the tooth or gums)",
            "A cracked, chipped, or fractured tooth",
            "Gum disease (gingivitis or periodontitis)",
            "Recent dental work or dental procedures",
            "Sinus infection (referred pain felt in the upper teeth)",
            "Teething in infants or wisdom teeth eruption in young adults"
        ],
        "red_flags": [
            "Toothache accompanied by swelling in your face, cheek, jaw, or neck lymph nodes",
            "A high fever, chills, or difficulty swallowing or breathing (signs of a spreading, severe infection)",
            "Severe, crushing chest pain or shortness of breath accompanied by jaw or tooth pain (referred pain from a heart attack)",
            "Tooth pain that is so severe it prevents sleeping or daily functioning"
        ],
        "when_to_see_doctor": [
            "Any toothache that lasts longer than 1 to 2 days (requires a dentist visit)",
            "Toothache accompanied by an earache, or pain when opening your mouth wide",
            "Visible swelling in the gums around the painful tooth",
            "A toothache that is accompanied by a fever"
        ],
        "self_care": [
            "Rinse your mouth thoroughly with warm salt water to clean out debris and reduce inflammation.",
            "Gently use dental floss to remove any food particles trapped between the teeth.",
            "Apply a cold compress or ice pack wrapped in a towel to the outside of your cheek.",
            "Take over-the-counter pain relievers, such as ibuprofen or acetaminophen, to manage pain temporarily.",
            "Do not place aspirin or other pain relievers directly against your gums or tooth, as this can cause chemical burns to the tissue."
        ]
    },
    "vomiting": {
        "title": "Vomiting",
        "url": "https://medlineplus.gov/nauseaandvomiting.html",
        "overview": "Vomiting is the forceful ejection of stomach contents through the mouth. It is a symptom of an underlying issue rather than a disease itself. Vomiting can be a protective reflex to eliminate toxins or a response to gastrointestinal irritation.",
        "causes": [
            "Gastroenteritis (stomach flu) or food poisoning from contaminated food",
            "Pregnancy (morning sickness), common in the early stages",
            "Motion sickness, vertigo, or inner ear imbalance",
            "Viral or bacterial infections elsewhere in the body",
            "Concussion, head injury, or increased intracranial pressure",
            "Side effects of medications, chemotherapy, or excessive alcohol consumption",
            "Gastrointestinal blockages or inflammation (e.g., gallbladder, pancreas)"
        ],
        "red_flags": [
            "Vomiting blood, or material that looks like dark coffee grounds",
            "Vomiting accompanied by a stiff neck, severe headache, confusion, or lethargy",
            "Severe, sudden, or worsening abdominal pain",
            "Signs of severe dehydration (dry mouth, extreme thirst, confusion, little or no urination, dark urine)",
            "Vomiting that is persistent and prevents you from keeping any fluids down for more than 12-24 hours",
            "Vomiting yellow-green fluid (bile)"
        ],
        "when_to_see_doctor": [
            "Vomiting that lasts for more than 24-48 hours in adults (or 12-24 hours in children)",
            "Vomiting accompanied by a high fever",
            "Frequent, recurring episodes of vomiting without an obvious cause"
        ],
        "self_care": [
            "Avoid eating solid foods for a few hours after vomiting.",
            "Sip small amounts of clear fluids (water, clear broths, diluted sports drinks, or oral rehydration solutions) frequently.",
            "Do not drink large quantities of liquid at once, as this can trigger the vomiting reflex again.",
            "Gradually reintroduce bland foods (like crackers, toast, plain rice) once you have kept fluids down for several hours.",
            "Rest and avoid sudden movements."
        ]
    },
    "weight_gain": {
        "title": "Weight Gain",
        "url": "https://medlineplus.gov/ency/article/003084.htm",
        "overview": "Weight gain is an increase in body weight, which can occur due to an increase in muscle mass, fat deposits, or excess fluid retention (edema). Unintentional or unexplained weight gain occurs when weight increases without a corresponding increase in food consumption or decrease in physical activity.",
        "causes": [
            "Dietary factors (excess calorie intake, processed foods) and lack of physical exercise",
            "Fluid retention (edema) due to heart failure, kidney disease, or liver failure",
            "Hormonal imbalances, such as hypothyroidism (underactive thyroid), Cushing's syndrome, or PCOS",
            "Medications (e.g., corticosteroids, antidepressants, anti-seizure drugs, diabetes medications)",
            "Chronic stress, high cortisol levels, and sleep deprivation"
        ],
        "red_flags": [
            "Rapid, unexplained weight gain (e.g., several pounds in a few days) accompanied by swelling in the legs, ankles, or abdomen",
            "Shortness of breath, difficulty breathing when lying down, or a persistent cough (signs of heart failure)",
            "Sudden weight gain during pregnancy, accompanied by swelling of hands/face and severe headaches (suspected preeclampsia)",
            "Weight gain accompanied by extreme fatigue, severe cold intolerance, and very dry skin"
        ],
        "when_to_see_doctor": [
            "Significant, unexplained weight gain that occurs without lifestyle changes",
            "Weight gain accompanied by other systemic symptoms like fatigue, swelling, or changes in heart rate",
            "Weight gain accompanied by changes in your menstrual cycle or abnormal hair growth"
        ],
        "self_care": [
            "Monitor weight changes by weighing yourself at the same time each day (preferably in the morning).",
            "Maintain a balanced, portion-controlled diet rich in vegetables, fruits, and lean proteins.",
            "Engage in regular physical activity, aiming for at least 150 minutes of moderate exercise per week.",
            "Limit sodium (salt) intake, which can encourage fluid retention, especially if swelling is present.",
            "Establish healthy sleep habits and practice stress management techniques."
        ]
    },
    "weight_loss": {
        "title": "Weight Loss",
        "url": "https://medlineplus.gov/ency/article/003107.htm",
        "overview": "Weight loss is a decrease in body weight. Unintentional weight loss is a significant, unexplained drop in weight (typically 5% or more of body weight over a 6 to 12-month period) that occurs without dieting, exercise, or changes in eating habits. It is a symptom that always warrants a medical evaluation.",
        "causes": [
            "Hyperthyroidism (overactive thyroid gland)",
            "Diabetes mellitus (especially undiagnosed or uncontrolled)",
            "Gastrointestinal disorders (e.g., celiac disease, Crohn's disease, peptic ulcers)",
            "Chronic infections (e.g., tuberculosis, HIV/AIDS)",
            "Cancer or underlying malignancies",
            "Mental health conditions, such as depression, severe anxiety, or eating disorders",
            "Side effects of medications or substance use",
            "Nutritional deficiencies or malabsorption issues"
        ],
        "red_flags": [
            "Unintentional weight loss accompanied by a persistent fever, chills, or drenching night sweats",
            "Severe, constant abdominal pain, bloating, or changes in bowel habits (blood in stool, chronic diarrhea)",
            "Difficulty swallowing (dysphagia) or persistent vomiting",
            "Extreme fatigue, muscle weakness, or muscle wasting",
            "Swollen lymph nodes in the neck, armpits, or groin",
            "Shortness of breath or a chronic cough"
        ],
        "when_to_see_doctor": [
            "Any unexplained weight loss of 5% or more of your body weight within a 6 to 12-month period",
            "Weight loss accompanied by a noticeable decrease in energy, chronic pain, or changes in appetite",
            "Unexplained weight loss in older adults or individuals with chronic health conditions"
        ],
        "self_care": [
            "Focus on eating nutrient-dense, calorie-dense foods (such as nuts, seeds, nut butters, avocados, and cheese).",
            "Eat small, frequent meals or snacks throughout the day rather than three large meals.",
            "Drink high-calorie beverages like smoothies or protein shapes between meals.",
            "Keep a food diary to track what you eat, when you eat, and any symptoms you experience.",
            "Avoid skipping meals and seek a prompt medical evaluation to address the root cause."
        ]
    }
}

DATA_DIR = "data/symptoms"

def main():
    print("Starting symptom data update script...")
    os.makedirs(DATA_DIR, exist_ok=True)
    
    for filename, data in SYMPTOMS_DATA.items():
        filepath = os.path.join(DATA_DIR, f"{filename}.md")
        
        # Build Markdown content
        content = f"# {data['title']}\n\n"
        content += f"**Source:** [MedlinePlus]({data['url']})\n\n"
        content += f"## Overview\n{data['overview']}\n\n"
        
        content += "## Common Causes\n"
        for cause in data['causes']:
            content += f"- {cause}\n"
        content += "\n"
        
        content += "## Possible Risks and Red Flags (When to Seek Immediate Medical Attention)\n"
        for red_flag in data['red_flags']:
            content += f"- {red_flag}\n"
        content += "\n"
        
        content += "## When to Contact a Medical Professional\n"
        for item in data['when_to_see_doctor']:
            content += f"- {item}\n"
        content += "\n"
        
        content += "## Self-Care and Home Remedies\n"
        for item in data['self_care']:
            content += f"- {item}\n"
        
        # Write to file
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        
        print(f"Updated: {filepath}")
        
    print("Finished updating all symptom files.")

if __name__ == "__main__":
    main()
