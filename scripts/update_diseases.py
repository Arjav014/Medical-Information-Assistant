import os

DISEASES_DATA = {
    "acid_reflux_(gerd)": {
        "title": "Acid Reflux (GERD)",
        "url": "https://medlineplus.gov/gerd.html",
        "overview": "Gastroesophageal Reflux Disease (GERD) is a chronic, more severe form of acid reflux. It occurs when stomach acid frequently flows back into the tube connecting your mouth and stomach (esophagus). This backflow (reflux) can irritate the lining of your esophagus, leading to inflammation and cellular changes over time.",
        "symptoms": [
            "Heartburn (a burning sensation in the chest, usually after eating, which may be worse at night or when lying down)",
            "Acid regurgitation (a sour or bitter-tasting fluid backed up into the throat or mouth)",
            "Chest pain or upper abdominal discomfort",
            "Difficulty swallowing (dysphagia) or a sensation of a lump in the throat",
            "Chronic dry cough, laryngitis, or hoarseness",
            "New or worsening asthma, or disrupted sleep patterns"
        ],
        "causes": [
            "Weakness or inappropriate relaxation of the lower esophageal sphincter (LES), the muscular ring that acts as a valve between the esophagus and stomach.",
            "Increased abdominal pressure due to obesity, pregnancy, or hiatal hernia.",
            "Smoking, alcohol consumption, and eating large or high-fat meals which relax the LES.",
            "Non-contagious condition."
        ],
        "treatment": [
            "Lifestyle modifications: losing weight, eating smaller meals, avoiding lying down for 2-3 hours after eating, and elevating the head of the bed.",
            "Over-the-counter or prescription antacids, H2 blockers (e.g., famotidine), or proton pump inhibitors (e.g., omeprazole) to reduce or block stomach acid.",
            "Prokinetic medications to help empty the stomach faster.",
            "Surgical interventions (such as fundoplication) in severe cases that do not respond to medication."
        ],
        "risks": [
            "Esophagitis: severe inflammation and erosion of the esophageal lining.",
            "Esophageal stricture: narrowing of the esophagus due to scar tissue, causing swallowing difficulties.",
            "Esophageal ulcers: painful open sores in the lining of the esophagus.",
            "Barrett's esophagus: cellular changes in the esophageal lining that increase the risk of developing esophageal cancer."
        ],
        "prevention": [
            "Avoid trigger foods and drinks: fatty/greasy foods, chocolate, caffeine, alcohol, peppermint, onions, citrus, and tomato-based products.",
            "Avoid eating within 3 hours of bedtime.",
            "Maintain a healthy body weight.",
            "Quit smoking."
        ]
    },
    "anemia": {
        "title": "Anemia",
        "url": "https://medlineplus.gov/anemia.html",
        "overview": "Anemia is a common blood condition that occurs when the body lacks enough healthy red blood cells or hemoglobin to carry sufficient oxygen to the tissues. Hemoglobin is the iron-rich protein in red blood cells that binds oxygen.",
        "symptoms": [
            "Extreme fatigue and weakness",
            "Pale, yellowish, or cold skin",
            "Shortness of breath or dizziness, especially during exertion",
            "Irregular or rapid heartbeat (palpitations)",
            "Cold hands and feet",
            "Chest pain or headaches"
        ],
        "causes": [
            "Blood loss from injury, surgery, heavy menstruation, or gastrointestinal bleeding.",
            "Decreased or faulty red blood cell production due to nutritional deficiencies (iron, vitamin B12, or folate), chronic inflammatory diseases, kidney failure, or bone marrow disorders.",
            "Destruction of red blood cells (hemolytic anemia) caused by autoimmune disorders, infections, or genetic conditions like sickle cell disease.",
            "Non-contagious condition."
        ],
        "treatment": [
            "Iron supplementation (oral tablets or intravenous iron).",
            "Vitamin B12 injections or oral folate supplements.",
            "Dietary changes to increase intake of iron and vitamins.",
            "Prescription medications (like erythropoietin) to stimulate red blood cell production.",
            "Blood transfusions or bone marrow transplants in severe, life-threatening cases."
        ],
        "risks": [
            "Severe, constant exhaustion that prevents daily functioning.",
            "Pregnancy complications, including premature birth and low birth weight.",
            "Heart problems: the heart must pump more blood to compensate for low oxygen, potentially leading to arrhythmia, an enlarged heart, or heart failure.",
            "Increased susceptibility to infections."
        ],
        "prevention": [
            "Eat a nutrient-dense diet containing iron-rich foods (red meat, poultry, fish, beans, dark green leafy vegetables, and iron-fortified cereals).",
            "Ensure adequate intake of Vitamin B12 and folate.",
            "Consume foods rich in Vitamin C (citrus fruits, bell peppers), which significantly enhance iron absorption in the gut."
        ]
    },
    "anxiety_disorder": {
        "title": "Anxiety Disorder",
        "url": "https://medlineplus.gov/anxiety.html",
        "overview": "Anxiety disorders involve excessive, persistent, and unrealistic worry, fear, or anxiety about everyday situations. Unlike temporary anxiety felt before a major event, anxiety disorders are chronic, interfere with daily activities, and are not easily controlled.",
        "symptoms": [
            "Persistent, uncontrollable worry or apprehension",
            "Restlessness, nervousness, or feeling keyed up or on edge",
            "Physical fatigue and muscle tension (especially in neck and shoulders)",
            "Difficulty concentrating, mind going blank, or irritability",
            "Sleep disturbances (difficulty falling or staying asleep)",
            "Panic attacks: sudden episodes of intense fear with heart palpitations, sweating, trembling, shortness of breath, choking sensations, or chest pain"
        ],
        "causes": [
            "An interaction of genetics, brain chemistry (neurotransmitter imbalances), environmental stressors, personality factors, and trauma.",
            "Medical conditions (e.g., thyroid problems, heart disease) can sometimes trigger anxiety.",
            "Non-contagious condition."
        ],
        "treatment": [
            "Psychotherapy: Cognitive Behavioral Therapy (CBT) is highly effective for identifying and changing negative thought patterns.",
            "Medications: selective serotonin reuptake inhibitors (SSRIs), serotonin-norepinephrine reuptake inhibitors (SNRIs), or beta-blockers to manage physical symptoms.",
            "Short-term usage of anti-anxiety medications (benzodiazepines) under strict medical supervision.",
            "Lifestyle modifications: regular exercise, sleep hygiene, and stress-reduction programs."
        ],
        "risks": [
            "Clinical depression or co-occurring mental health disorders.",
            "Substance abuse (using alcohol or drugs to self-medicate).",
            "Chronic physical conditions: high blood pressure, chronic pain, and gastrointestinal issues (like IBS).",
            "Social isolation and impairment in school, work, or relationships."
        ],
        "prevention": [
            "Seek early treatment at the first sign of persistent, unmanageable worry.",
            "Avoid or limit stimulants: caffeine, nicotine, and over-the-counter decongestants.",
            "Stay physically active and maintain a supportive social network."
        ]
    },
    "arthritis": {
        "title": "Arthritis",
        "url": "https://medlineplus.gov/arthritis.html",
        "overview": "Arthritis is an informal term representing over 100 joint diseases that cause pain and swelling in one or more joints. The two most common types are Osteoarthritis (OA, cartilage breakdown due to wear and tear) and Rheumatoid Arthritis (RA, an autoimmune disease where the immune system attacks joint tissues).",
        "symptoms": [
            "Joint pain, aching, or throbbing",
            "Stiffness in the affected joints, particularly in the morning or after periods of inactivity",
            "Swelling, redness, and warmth in the joint area",
            "Decreased range of motion or difficulty moving the joint",
            "Deformity of the joint (common in advanced osteoarthritis or rheumatoid arthritis)"
        ],
        "causes": [
            "Osteoarthritis: mechanical wear and tear of the cushioning cartilage at the ends of bones over time, joint injuries, aging, or obesity.",
            "Rheumatoid arthritis: an autoimmune response where the body's immune system attacks the synovium (lining of the joint capsule).",
            "Infectious arthritis: bacteria or viruses infecting the joint space.",
            "Gout: accumulation of uric acid crystals in the joint.",
            "Non-contagious condition (except for rare infectious arthritis, though the joint disease itself is not transmitted)."
        ],
        "treatment": [
            "Analgesics (acetaminophen) and NSAIDs (ibuprofen, naproxen, diclofenac) to relieve pain and reduce inflammation.",
            "Disease-modifying antirheumatic drugs (DMARDs) or biologic therapies for autoimmune arthritis (RA).",
            "Physical therapy and low-impact exercise to improve joint flexibility and strengthen surrounding muscles.",
            "Corticosteroid injections directly into the joint capsule.",
            "Joint replacement surgery (e.g., total knee or hip replacement) in severe cases."
        ],
        "risks": [
            "Chronic pain and progressive joint damage or deformity.",
            "Significant loss of mobility, leading to difficulty walking, climbing stairs, or performing self-care.",
            "Increased risk of falls and disability.",
            "Side effects from chronic NSAID use (gastrointestinal bleeding, kidney damage)."
        ],
        "prevention": [
            "Maintain a healthy body weight to reduce mechanical stress on weight-bearing joints (knees, hips, spine).",
            "Protect joints from injuries during sports or physical labor.",
            "Engage in regular low-impact exercise (swimming, walking, cycling) to keep joints moving and muscles strong."
        ]
    },
    "asthma": {
        "title": "Asthma",
        "url": "https://medlineplus.gov/asthma.html",
        "overview": "Asthma is a chronic inflammatory disorder of the airways in the lungs. It causes the airways to become swollen, hypersensitive, and narrow, and can cause excess mucus production. This constriction (bronchospasm) makes breathing difficult and can trigger coughing, wheezing, and shortness of breath.",
        "symptoms": [
            "Shortness of breath or difficulty catching one's breath",
            "Chest tightness, pressure, or pain",
            "Wheezing (a high-pitched whistling sound when exhaling, especially in children)",
            "Chronic cough, particularly at night, early in the morning, or during exercise",
            "Asthma attacks: acute worsening of symptoms that do not respond to initial medication"
        ],
        "causes": [
            "A combination of genetic susceptibility and environmental exposures.",
            "Common triggers include allergens (pollen, dust mites, mold, pet dander), viral respiratory infections, tobacco smoke, cold air, air pollution, exercise, and strong chemical fumes.",
            "Non-contagious condition."
        ],
        "treatment": [
            "Quick-relief (rescue) medications: short-acting beta-agonists (e.g., albuterol/salbutamol) to quickly relax airway muscles during attacks.",
            "Long-term control medications: inhaled corticosteroids to reduce chronic airway inflammation and prevent attacks.",
            "Leukotriene modifiers (oral medications) and biologic therapies for severe asthma.",
            "Use of a spacer device with inhalers to improve drug delivery to the lungs.",
            "Avoiding known triggers."
        ],
        "risks": [
            "Severe, life-threatening asthma attacks (status asthmaticus) that can cause respiratory failure.",
            "Airway remodeling: permanent structural changes and narrowing of the airways from chronic untreated inflammation.",
            "Disrupted sleep, absenteeism from school/work, and decreased ability to exercise.",
            "Complications from long-term oral steroid use if required for severe attacks."
        ],
        "prevention": [
            "Consistently take prescribed controller medications, even when feeling completely healthy.",
            "Get annual influenza vaccines and stay up to date on pneumococcal vaccines to prevent respiratory infections.",
            "Monitor breathing and use an asthma action plan developed with your doctor to adjust treatment when symptoms escalate."
        ]
    },
    "bronchitis": {
        "title": "Bronchitis",
        "url": "https://medlineplus.gov/acutebronchitis.html",
        "overview": "Bronchitis is the inflammation of the mucous membranes lining the bronchial tubes, which carry air to and from your lungs. It can be acute (brief, often following a viral cold/flu) or chronic (long-term inflammation, a type of Chronic Obstructive Pulmonary Disease / COPD).",
        "symptoms": [
            "Persistent cough that frequently produces clear, white, yellowish, or green mucus (sputum)",
            "Fatigue and generalized body aches",
            "Shortness of breath or wheezing, especially during exertion",
            "Mild fever, chills, and nasal congestion",
            "Chest discomfort or soreness from coughing"
        ],
        "causes": [
            "Acute bronchitis: usually caused by respiratory viruses (same viruses that cause colds and influenza). Highly contagious, spreading via respiratory droplets.",
            "Chronic bronchitis: primarily caused by long-term cigarette smoking, or prolonged exposure to secondhand smoke, air pollution, dust, or toxic fumes. Non-contagious."
        ],
        "treatment": [
            "For acute bronchitis: rest, drink plenty of fluids, use humidifiers, and take over-the-counter cough suppressants or pain/fever reducers. Antibiotics are not useful as acute cases are viral.",
            "For chronic bronchitis: smoking cessation, bronchodilators, inhaled corticosteroids, oxygen therapy, and pulmonary rehabilitation.",
            "Avoidance of lung irritants."
        ],
        "risks": [
            "Progression to pneumonia (especially in older adults, young children, or those with compromised lung function).",
            "Development of chronic lung damage or respiratory failure in chronic bronchitis.",
            "Worsening of pre-existing asthma or COPD."
        ],
        "prevention": [
            "Avoid smoking and exposure to secondhand tobacco smoke.",
            "Wash hands frequently and use hand sanitizer to prevent viral transmission.",
            "Get an annual flu vaccine and pneumococcal vaccine if eligible."
        ]
    },
    "chickenpox": {
        "title": "Chickenpox",
        "url": "https://medlineplus.gov/chickenpox.html",
        "overview": "Chickenpox is a highly contagious viral infection caused by the Varicella-Zoster virus (VZV). It is characterized by an itchy, blister-like skin rash. VZV remains dormant in the body after infection and can reactivate later in life as Shingles.",
        "symptoms": [
            "An extremely itchy rash that progresses from flat red spots to fluid-filled blisters, which eventually rupture and crust over",
            "Fever, chills, and body aches",
            "Fatigue, headache, and irritability",
            "Loss of appetite"
        ],
        "causes": [
            "Infection with the Varicella-Zoster virus.",
            "Highly contagious from person to person. Spreads through inhalation of airborne droplets (coughing or sneezing) or direct contact with the fluid of chickenpox blisters."
        ],
        "treatment": [
            "Supportive care: rest, cool baths with colloidal oatmeal, and calamine lotion to ease itching.",
            "Fever reduction: use acetaminophen (never give aspirin to children or teens with chickenpox).",
            "Antiviral medications (such as acyclovir) for individuals at high risk of complications.",
            "Keep fingernails short and clean to prevent skin tearing from scratching."
        ],
        "risks": [
            "Secondary bacterial skin infections (like Staph or Strep infections) from scratching blisters, which can cause scarring.",
            "Dehydration from vomiting or mouth blisters.",
            "Pneumonia or brain inflammation (encephalitis), which are rare but severe.",
            "Severe complications in pregnant women (fetal varicella syndrome), newborns, and immunocompromised individuals.",
            "Reactivation as Shingles (Herpes Zoster) later in life."
        ],
        "prevention": [
            "Vaccination with the Varicella vaccine (two doses are highly effective at preventing the infection).",
            "Isolate infected individuals until all chickenpox blisters have completely crusted over."
        ]
    },
    "common_cold": {
        "title": "Common Cold",
        "url": "https://medlineplus.gov/commoncold.html",
        "overview": "The common cold is a mild, self-limiting viral infection of the upper respiratory tract. It primarily affects the nose and throat and is highly contagious.",
        "symptoms": [
            "Runny or stuffy nose (nasal congestion)",
            "Sore throat and coughing",
            "Sneezing and watery eyes",
            "Mild headache and body aches",
            "General feeling of being unwell (malaise)",
            "Low-grade fever (common in children, rare in adults)"
        ],
        "causes": [
            "Infection by any of more than 200 respiratory viruses, with Rhinoviruses being the most common type.",
            "Highly contagious. Spreads through airborne respiratory droplets when an infected person coughs or sneezes, or by touching contaminated surfaces and then touching your nose, mouth, or eyes."
        ],
        "treatment": [
            "Supportive care: getting plenty of rest and staying well-hydrated with water, tea, or broths.",
            "Symptom relief: saline nose drops, steam inhalation, throat lozenges, and humidifiers.",
            "Over-the-counter pain relievers and fever reducers (acetaminophen, ibuprofen) and decongestants.",
            "Antibiotics are completely ineffective against viral colds and should not be used."
        ],
        "risks": [
            "Acute sinusitis (sinus infection) or middle ear infection (otitis media), especially in children.",
            "Worsening of asthma, chronic bronchitis, or COPD.",
            "Progression to secondary bacterial infections like pneumonia in vulnerable individuals."
        ],
        "prevention": [
            "Wash hands regularly with soap and water for at least 20 seconds.",
            "Avoid touching your face, nose, or eyes with unwashed hands.",
            "Avoid close contact or sharing cups/utensils with individuals showing cold symptoms.",
            "Disinfect frequently touched surfaces."
        ]
    },
    "covid-19": {
        "title": "COVID-19 (Coronavirus Disease 2019)",
        "url": "https://medlineplus.gov/covid19coronavirusdisease2019.html",
        "overview": "COVID-19 is an infectious disease caused by the SARS-CoV-2 coronavirus. The illness can range from asymptomatic or mild symptoms to severe respiratory failure and systemic complications.",
        "symptoms": [
            "Fever, chills, and fatigue",
            "Cough, shortness of breath, or difficulty breathing",
            "Muscle aches, body aches, and headaches",
            "New loss of taste or smell",
            "Sore throat, congestion, or runny nose",
            "Nausea, vomiting, or diarrhea"
        ],
        "causes": [
            "Infection with the SARS-CoV-2 virus.",
            "Highly contagious. Spreads primarily through respiratory droplets and aerosols when an infected person talks, coughs, sneezes, or breathes close to others."
        ],
        "treatment": [
            "For mild cases: rest, hydration, and over-the-counter fever/pain reducers.",
            "Prescription oral antivirals (like Paxlovid) for individuals at high risk of severe illness, started within 5 days of symptom onset.",
            "Hospital-based treatments: supplemental oxygen, intravenous antivirals (remdesivir), corticosteroids (dexamethasone), and immunomodulators.",
            "Mechanical ventilation for patients in respiratory failure."
        ],
        "risks": [
            "Severe viral pneumonia and Acute Respiratory Distress Syndrome (ARDS).",
            "Multiorgan failure (affecting kidneys, heart, and brain).",
            "Blood clots, strokes, and heart inflammation (myocarditis).",
            "Long COVID: symptoms (such as fatigue, brain fog, chest pain) that persist for weeks, months, or years after the initial infection."
        ],
        "prevention": [
            "Maintain up-to-date COVID-19 vaccinations and booster shots.",
            "Wear high-quality masks (like N95 or KN95) in crowded, poorly ventilated indoor areas.",
            "Isolate immediately if you test positive or experience symptoms."
        ]
    },
    "dengue_fever": {
        "title": "Dengue Fever",
        "url": "https://medlineplus.gov/dengue.html",
        "overview": "Dengue fever is a painful, debilitating mosquito-borne viral infection prevalent in tropical and subtropical regions. It is often called 'breakbone fever' due to the severe muscle and joint pain it causes.",
        "symptoms": [
            "Sudden onset of high fever (up to 104°F / 40°C)",
            "Severe headache and pain behind the eyes",
            "Intense muscle and joint pain",
            "Nausea, vomiting, and extreme fatigue",
            "Skin rash that usually appears 2-5 days after the fever begins",
            "Mild bleeding (such as nosebleeds, bleeding gums, or easy bruising)"
        ],
        "causes": [
            "Infection with any of four serotypes of the Dengue virus.",
            "Transmitted to humans through the bites of infected female Aedes mosquitoes (primarily Aedes aegypti). Not contagious from person to person."
        ],
        "treatment": [
            "No specific antiviral medication is available.",
            "Supportive therapy: bed rest and drinking plenty of fluids to avoid dehydration.",
            "Pain and fever management: use acetaminophen.",
            "**Critical Warning:** Avoid NSAIDs (like ibuprofen, naproxen, or aspirin) as they can worsen the risk of severe bleeding."
        ],
        "risks": [
            "Severe Dengue (Dengue Hemorrhagic Fever or Dengue Shock Syndrome), which is life-threatening.",
            "Internal bleeding, severe blood loss, and plasma leakage.",
            "Fluid accumulation in the chest or abdomen, respiratory distress, and shock.",
            "Severe organ impairment (heart, liver, kidneys) and death if untreated."
        ],
        "prevention": [
            "Prevent mosquito bites: use insect repellent (containing DEET or picaridin), wear long-sleeved shirts and long pants, and sleep under mosquito nets.",
            "Eliminate standing water around homes (flower pots, buckets, tires) to destroy mosquito breeding grounds.",
            "Dengue vaccines are available in some endemic areas for specific age groups with prior exposure."
        ]
    },
    "depression": {
        "title": "Depression",
        "url": "https://medlineplus.gov/depression.html",
        "overview": "Major Depressive Disorder is a serious, common mood disorder that persistently affects a person's thoughts, feelings, behaviors, and physical well-being. It is characterized by a persistent feeling of sadness, emptiness, and a loss of interest in activities once enjoyed.",
        "symptoms": [
            "Persistent sad, anxious, or empty mood",
            "Feelings of hopelessness, pessimism, worthlessness, or guilt",
            "Loss of interest or pleasure in hobbies and activities",
            "Fatigue, decreased energy, or feeling slowed down",
            "Difficulty concentrating, remembering, or making decisions",
            "Changes in sleep (insomnia or oversleeping) and appetite or weight",
            "Physical symptoms that do not respond to treatment (headaches, cramps, digestive issues)",
            "Thoughts of death or suicide, or suicide attempts"
        ],
        "causes": [
            "A combination of genetic predisposition, brain chemistry (neurotransmitter alterations), hormonal imbalances, chronic medical conditions, and environmental factors (stress, trauma, or loss).",
            "Non-contagious condition."
        ],
        "treatment": [
            "Psychotherapy: Cognitive Behavioral Therapy (CBT) and Interpersonal Therapy (IPT) help reframe thoughts and develop coping strategies.",
            "Medications: antidepressant prescriptions (SSRIs, SNRIs).",
            "Brain stimulation therapies (such as ECT or TMS) for treatment-resistant depression.",
            "Lifestyle adjustments: regular exercise, healthy sleep habits, and joining support groups."
        ],
        "risks": [
            "Increased risk of self-harm and suicide.",
            "Substance abuse or self-medicating with alcohol or drugs.",
            "Worsening of physical health conditions (heart disease, diabetes).",
            "Social isolation, unemployment, and relationship breakdown."
        ],
        "prevention": [
            "Seek early treatment at the first signs of persistent depressive symptoms.",
            "Manage stress, exercise regularly, and maintain supportive social relationships.",
            "Stay consistent with therapy or medication plans to prevent relapse."
        ]
    },
    "diabetes": {
        "title": "Diabetes",
        "url": "https://medlineplus.gov/diabetes.html",
        "overview": "Diabetes is a chronic metabolic disease characterized by elevated levels of blood glucose (blood sugar). In Type 1 diabetes, the immune system destroys insulin-producing cells; in Type 2, the body develops resistance to insulin and fails to make enough to regulate glucose.",
        "symptoms": [
            "Increased thirst (polydipsia) and hunger (polyphagia)",
            "Frequent urination (polyuria), often waking the patient at night",
            "Unexplained weight loss (more common in Type 1)",
            "Extreme fatigue and irritability",
            "Blurry vision",
            "Slow-healing sores or frequent infections (skin, gums, or vaginal)"
        ],
        "causes": [
            "Type 1 diabetes: an autoimmune reaction where the body's immune system mistakenly attacks and destroys insulin-producing beta cells in the pancreas.",
            "Type 2 diabetes: progressive insulin resistance (where body cells do not respond effectively to insulin), strongly linked to obesity, lack of exercise, genetics, and age.",
            "Gestational diabetes: insulin resistance triggered by pregnancy hormones.",
            "Non-contagious condition."
        ],
        "treatment": [
            "For Type 1: daily lifelong insulin therapy (via injection or pump) and frequent blood glucose monitoring.",
            "For Type 2: healthy meal planning, regular physical activity, weight loss, oral antidiabetic drugs (like metformin), and injectable medications including insulin.",
            "Regular HbA1c tests, blood pressure checks, cholesterol screenings, and annual foot and eye exams."
        ],
        "risks": [
            "Cardiovascular disease: heart attacks, strokes, and peripheral artery disease.",
            "Diabetic neuropathy: nerve damage, leading to numbness, tingling, and chronic ulcers, which can require foot amputations.",
            "Diabetic nephropathy: kidney damage leading to chronic kidney disease or kidney failure.",
            "Diabetic retinopathy: damage to retinal blood vessels, which can lead to blindness.",
            "Acute emergencies: Diabetic Ketoacidosis (DKA, mostly Type 1) or Hyperosmolar Hyperglycemic State (HHS, Type 2)."
        ],
        "prevention": [
            "Type 1 diabetes is not preventable.",
            "Type 2 diabetes can be prevented or significantly delayed by maintaining a healthy weight, eating a balanced diet low in refined carbs, and staying physically active."
        ]
    },
    "eczema": {
        "title": "Eczema",
        "url": "https://medlineplus.gov/eczema.html",
        "overview": "Eczema (atopic dermatitis) is a chronic, inflammatory skin condition characterized by dry, red, and intensely itchy skin patches. It is common in children but can persist or develop in adults.",
        "symptoms": [
            "Intense itching (pruritus), which is often worse at night",
            "Dry, sensitive skin",
            "Red to brownish-gray patches, especially on the hands, feet, ankles, wrists, neck, upper chest, and inside bend of elbows/knees",
            "Small raised bumps that can leak fluid and crust over when scratched",
            "Thickened, cracked, scaly, or raw skin from chronic scratching"
        ],
        "causes": [
            "A genetic variation that affects the skin's barrier function, reducing its ability to retain moisture and protect against allergens, irritants, and bacteria.",
            "Triggers include dry air, harsh soaps/detergents, stress, specific fabrics (wool), dust mites, and food allergens.",
            "Non-contagious condition."
        ],
        "treatment": [
            "Regular use of thick, fragrance-free moisturizers (ointments or creams) immediately after bathing.",
            "Topical corticosteroid creams or ointments to reduce swelling, redness, and itching.",
            "Topical calcineurin inhibitors (prescription non-steroid creams).",
            "Oral antihistamines to help manage severe itching, especially for sleep.",
            "Phototherapy (controlled UV light therapy) or systemic biologic treatments (e.g., Dupixent) for moderate-to-severe cases."
        ],
        "risks": [
            "Secondary bacterial skin infections (such as impetigo or cellulitis) caused by bacteria (Staph aureus) entering scratched, broken skin.",
            "Neurodermatitis: chronic scratching that makes skin permanently thick, leathery, and dark.",
            "Sleep disturbances and reduced quality of life due to constant itchiness."
        ],
        "prevention": [
            "Moisturize your skin at least twice a day.",
            "Identify and avoid known triggers that flare your eczema.",
            "Take short (10-15 minute) baths or showers using lukewarm water and mild, unscented soap.",
            "Pat dry gently with a towel; do not rub the skin."
        ]
    },
    "food_poisoning": {
        "title": "Food Poisoning",
        "url": "https://medlineplus.gov/foodborneillness.html",
        "overview": "Food poisoning (foodborne illness) is an acute gastrointestinal disorder caused by consuming food or water contaminated with pathogenic bacteria, viruses, parasites, or their toxins.",
        "symptoms": [
            "Nausea and vomiting",
            "Watery or bloody diarrhea",
            "Abdominal pain and cramping",
            "Fever and chills",
            "Headache and muscle weakness"
        ],
        "causes": [
            "Contamination of food by bacteria (e.g., Salmonella, E. coli, Listeria, Campylobacter), viruses (e.g., Norovirus), or parasites.",
            "Occurs due to improper food storage, undercooking, poor hand hygiene, or cross-contamination during preparation.",
            "Not directly contagious from person to person (except through fecal-oral route due to inadequate handwashing)."
        ],
        "treatment": [
            "The primary treatment is fluid replacement: drink plenty of water, broths, or oral rehydration solutions in small, frequent sips.",
            "Rest.",
            "Avoid anti-diarrheal medications without a doctor's advice, as they can prevent the body from expelling the toxins.",
            "Intravenous fluids in severe cases of dehydration.",
            "Antibiotics may be prescribed for specific, severe bacterial food poisoning (e.g., Listeria)."
        ],
        "risks": [
            "Severe dehydration and electrolyte imbalance, which can be life-threatening in infants, elderly, and immunocompromised individuals.",
            "Hemolytic Uremic Syndrome (HUS): a rare complication from specific E. coli strains causing red blood cell destruction and acute kidney failure.",
            "Chronic complications like reactive arthritis or Guillain-Barre syndrome (following Campylobacter infection)."
        ],
        "prevention": [
            "**Clean:** Wash hands, utensils, and cutting boards frequently.",
            "**Separate:** Keep raw meat, poultry, and seafood separate from ready-to-eat foods.",
            "**Cook:** Cook foods to safe internal temperatures (e.g., 165°F for poultry).",
            "**Chill:** Refrigerate perishable foods within 2 hours of cooking or purchase."
        ]
    },
    "gastroenteritis": {
        "title": "Gastroenteritis",
        "url": "https://medlineplus.gov/gastroenteritis.html",
        "overview": "Gastroenteritis, commonly referred to as the 'stomach flu', is an acute inflammation of the mucous membranes lining the stomach and the intestines. It is most frequently viral in origin.",
        "symptoms": [
            "Watery diarrhea (usually non-bloody)",
            "Nausea and vomiting",
            "Abdominal cramps and pain",
            "Low-grade fever and chills",
            "Muscle aches, headache, and fatigue"
        ],
        "causes": [
            "Viral infections, primarily Norovirus (most common in adults) and Rotavirus (most common in children).",
            "Bacterial infections (from food/water contamination) or parasites.",
            "Highly contagious. Spreads via the fecal-oral route through close personal contact, sharing food or utensils, or touching contaminated surfaces and then touching your mouth."
        ],
        "treatment": [
            "Focus primarily on preventing dehydration: sip water, clear broths, or oral rehydration solutions frequently.",
            "Avoid solid foods for the first few hours; gradually introduce bland, easy-to-digest foods (rice, applesauce, toast).",
            "Avoid dairy, caffeine, alcohol, nicotine, and greasy or highly seasoned foods.",
            "Rest."
        ],
        "risks": [
            "Severe dehydration and loss of essential electrolytes, which can lead to shock, organ damage, or death if untreated, especially in infants, older adults, and individuals with weakened immune systems."
        ],
        "prevention": [
            "Wash hands thoroughly and frequently with soap and water, especially after using the bathroom and before eating.",
            "Disinfect contaminated surfaces (such as toilet handles, faucets, and countertops) with a bleach-based cleaner during outbreaks.",
            "Vaccination with the Rotavirus vaccine for infants."
        ]
    },
    "hypertension": {
        "title": "Hypertension",
        "url": "https://medlineplus.gov/highbloodpressure.html",
        "overview": "Hypertension (high blood pressure) is a chronic medical condition where the force of the blood flowing through your blood vessels is consistently too high (typically 130/80 mmHg or higher). It is known as the 'silent killer' because it rarely causes warning symptoms but damages organs over time.",
        "symptoms": [
            "Typically asymptomatic (no symptoms).",
            "Severe hypertension or a hypertensive crisis can cause: severe headaches, chest pain, shortness of breath, nosebleeds, dizziness, anxiety, or visual changes."
        ],
        "causes": [
            "Primary (essential) hypertension: develops gradually over years with no single identifiable cause, linked to genetics, high sodium diets, obesity, physical inactivity, stress, and aging.",
            "Secondary hypertension: caused by an underlying medical condition (kidney disease, thyroid disorders, sleep apnea, or specific medications).",
            "Non-contagious condition."
        ],
        "treatment": [
            "Lifestyle changes: following the DASH diet, reducing sodium, regular exercise, losing weight, quitting smoking, and managing stress.",
            "Antihypertensive medications: diuretics (water pills), ACE inhibitors, angiotensin II receptor blockers (ARBs), calcium channel blockers, or beta-blockers.",
            "Regular blood pressure monitoring at home."
        ],
        "risks": [
            "Heart attack and stroke: high pressure damages and stiffens arteries (atherosclerosis).",
            "Aneurysm: weakening and bulging of blood vessels.",
            "Heart failure: the heart muscle thickens to pump against high pressure.",
            "Chronic kidney disease or kidney failure due to damaged blood vessels in the kidneys.",
            "Vision loss (retinopathy) and vascular dementia."
        ],
        "prevention": [
            "Maintain a healthy weight (BMI between 18.5 and 24.9).",
            "Limit sodium intake to under 2,300 mg/day (ideally 1,500 mg/day).",
            "Engage in at least 150 minutes of moderate aerobic exercise weekly.",
            "Limit alcohol intake and avoid tobacco products."
        ]
    },
    "hyperthyroidism": {
        "title": "Hyperthyroidism",
        "url": "https://medlineplus.gov/hyperthyroidism.html",
        "overview": "Hyperthyroidism is a condition in which the thyroid gland is overactive and produces excessive amounts of thyroid hormones (thyroxine/T4 and triiodothyronine/T3). This excess accelerates the body's metabolic processes.",
        "symptoms": [
            "Rapid heart rate (tachycardia), palpitations, or irregular heartbeat (atrial fibrillation)",
            "Unexplained weight loss despite an increased appetite",
            "Nervousness, anxiety, irritability, and mood swings",
            "Fine tremors in the hands and fingers",
            "Increased sweating and sensitivity to heat",
            "Changes in menstrual patterns in women",
            "More frequent bowel movements",
            "Muscle weakness, fatigue, and difficulty sleeping"
        ],
        "causes": [
            "Graves' disease: an autoimmune disorder where antibodies stimulate the thyroid to produce excess hormone (most common cause).",
            "Hyperfunctioning thyroid nodules (toxic adenoma or toxic multinodular goiter).",
            "Thyroiditis (inflammation of the thyroid gland).",
            "Non-contagious condition."
        ],
        "treatment": [
            "Antithyroid medications (such as methimazole or propylthiouracil) to block hormone production.",
            "Radioactive iodine therapy: taken orally, it is absorbed by the thyroid and causes the gland to shrink, reducing hormone levels.",
            "Beta-blockers to manage symptoms like rapid heart rate, tremors, and anxiety.",
            "Thyroidectomy: surgical removal of all or part of the thyroid gland (requires lifelong thyroid hormone replacement afterward)."
        ],
        "risks": [
            "Atrial fibrillation (heart arrhythmia), congestive heart failure, and stroke.",
            "Osteoporosis (weak, brittle bones) due to excess thyroid hormone interfering with calcium absorption.",
            "Graves' ophthalmopathy: eye problems causing double vision, light sensitivity, eye pain, or bulging eyeballs.",
            "Thyroid Storm: a rare, life-threatening emergency characterized by high fever, rapid heart rate, vomiting, diarrhea, and confusion."
        ],
        "prevention": [
            "Cannot be prevented in most cases, but early diagnosis and adherence to treatment prevent severe cardiac and bone complications."
        ]
    },
    "hypothyroidism": {
        "title": "Hypothyroidism",
        "url": "https://medlineplus.gov/hypothyroidism.html",
        "overview": "Hypothyroidism is a common condition where the thyroid gland is underactive and fails to produce enough essential thyroid hormones. This deficiency slows down the body's metabolism.",
        "symptoms": [
            "Persistent fatigue, sluggishness, and muscle weakness",
            "Unexplained weight gain or difficulty losing weight",
            "Increased sensitivity to cold temperatures",
            "Constipation",
            "Dry, pale skin, dry/thinning hair, and brittle nails",
            "Puffy face and a hoarse voice",
            "Elevated blood cholesterol levels",
            "Muscle aches, tenderness, and joint stiffness",
            "Depression, memory issues, or heavy/irregular menstrual periods"
        ],
        "causes": [
            "Hashimoto's thyroiditis: an autoimmune disorder where the immune system attacks and damages the thyroid gland (most common cause).",
            "Treatment for hyperthyroidism (radioactive iodine or surgical removal of the thyroid).",
            "Radiation therapy to the neck area.",
            "Iodine deficiency in the diet.",
            "Non-contagious condition."
        ],
        "treatment": [
            "Lifelong daily treatment with synthetic thyroid hormone (levothyroxine), which acts as a replacement.",
            "Regular blood tests to monitor thyroid-stimulating hormone (TSH) levels to ensure correct dosage adjustment."
        ],
        "risks": [
            "Goiter: enlargement of the thyroid gland, which can cause swallowing or breathing difficulties.",
            "Heart problems: elevated LDL cholesterol, increased risk of heart disease, and heart failure.",
            "Peripheral neuropathy: nerve damage causing pain, numbness, or tingling in the limbs.",
            "Infertility and pregnancy complications.",
            "Myxedema coma: a rare, life-threatening medical emergency triggered by infection or cold exposure in untreated severe hypothyroidism, causing extreme cold intolerance, drowsiness, lethargy, and unconsciousness."
        ],
        "prevention": [
            "Not preventable, but easily diagnosed with a simple blood test and highly manageable with hormone therapy."
        ]
    },
    "influenza": {
        "title": "Influenza",
        "url": "https://medlineplus.gov/flu.html",
        "overview": "Influenza (commonly known as the 'flu') is a highly contagious viral infection of the respiratory tract (nose, throat, and lungs). It is distinct from the common cold and stomach flu, and can cause severe illness or complications in high-risk individuals.",
        "symptoms": [
            "Sudden onset of high fever and shaking chills",
            "Severe muscle aches, joint pain, and body aches",
            "Extreme fatigue and weakness",
            "Headache",
            "Dry cough, sore throat, and nasal congestion",
            "Vomiting and diarrhea (more common in children than adults)"
        ],
        "causes": [
            "Infection with Influenza viruses (predominantly Influenza A and B strains).",
            "Highly contagious. Spreads through airborne respiratory droplets when an infected person coughs, sneezes, or talks, or by touching contaminated surfaces."
        ],
        "treatment": [
            "Rest, isolation, and drinking plenty of fluids.",
            "Over-the-counter fever reducers and pain relievers (ibuprofen or acetaminophen) to manage muscle aches.",
            "Prescription antiviral medications (such as oseltamivir / Tamiflu) to shorten the illness and reduce complications, most effective when started within 48 hours of symptom onset.",
            "Antibiotics are completely ineffective against influenza unless a secondary bacterial infection develops."
        ],
        "risks": [
            "Secondary bacterial pneumonia or primary viral pneumonia, which can be fatal.",
            "Acute bronchitis, sinus infections, and middle ear infections.",
            "Myocarditis (heart inflammation) or encephalitis (brain inflammation).",
            "Worsening of chronic medical conditions (such as asthma, COPD, or congestive heart failure)."
        ],
        "prevention": [
            "Receive an annual influenza vaccine.",
            "Practice frequent handwashing with soap and water.",
            "Avoid close contact with individuals who are sick.",
            "Cover coughs and sneezes, and stay home if you develop flu symptoms."
        ]
    },
    "kidney_stones": {
        "title": "Kidney Stones",
        "url": "https://medlineplus.gov/kidneystones.html",
        "overview": "Kidney stones (nephrolithiasis) are hard, crystalline deposits made of minerals and acid salts (typically calcium oxalate) that form inside the kidneys. They cause severe pain when they pass from the kidney through the ureters to the bladder.",
        "symptoms": [
            "Severe, sharp pain in the side and back, below the ribs (flank pain)",
            "Pain that radiates to the lower abdomen and groin area",
            "Pain that comes in waves and fluctuates in intensity",
            "Pain or burning sensation during urination",
            "Pink, red, or brown urine (hematuria) or cloudy/foul-smelling urine",
            "Nausea and vomiting",
            "Fever and chills (if an infection is present)"
        ],
        "causes": [
            "High concentration of crystal-forming minerals (calcium, oxalate, uric acid) relative to fluid in the urine.",
            "Primary cause is chronic dehydration (inadequate water intake).",
            "Diets high in sodium, animal protein, or oxalate-rich foods.",
            "Obesity, digestive diseases, gastric bypass surgery, and family history.",
            "Non-contagious condition."
        ],
        "treatment": [
            "For small stones: drinking plenty of fluids (2-3 liters/day), taking pain medications, and alpha-blockers to relax ureter muscles.",
            "For large stones or those causing obstruction: Extracorporeal Shock Wave Lithotripsy (ESWL) to shatter stones, ureteroscopy with laser fragmentation, or percutaneous nephrolithotomy (surgery).",
            "Treating any underlying metabolic issues or infections."
        ],
        "risks": [
            "Urinary tract obstruction (blocking urine flow).",
            "Kidney damage or loss of function if the obstruction is left untreated.",
            "Recurrent urinary tract infections (UTIs) or severe kidney infections (pyelonephritis)."
        ],
        "prevention": [
            "Stay well-hydrated: drink enough water to produce at least 2 liters of clear urine daily.",
            "Reduce dietary sodium and limit animal protein intake.",
            "Eat calcium-rich foods alongside oxalate-rich foods to bind oxalate in the gut before it reaches the kidneys."
        ]
    },
    "malaria": {
        "title": "Malaria",
        "url": "https://medlineplus.gov/malaria.html",
        "overview": "Malaria is a life-threatening, mosquito-borne blood disease caused by Plasmodium parasites. It is common in tropical and subtropical regions and is characterized by acute, cyclical febrile episodes.",
        "symptoms": [
            "Cyclical attacks: starting with shivering and chills, followed by a high fever, and ending with sweating and exhaustion",
            "Severe headache and muscle aches",
            "Fatigue, nausea, vomiting, and diarrhea",
            "Anemia (due to destruction of red blood cells)",
            "Jaundice (yellowing of the skin and eyes)"
        ],
        "causes": [
            "Infection with Plasmodium parasites (P. falciparum is the most dangerous species).",
            "Transmitted to humans through the bites of infected female Anopheles mosquitoes. Non-contagious from person to person."
        ],
        "treatment": [
            "Prescription antimalarial medications (such as Artemisinin-based Combination Therapies / ACTs, chloroquine, or atovaquone-proguanil).",
            "Hospitalization and intravenous antimalarials for severe cases.",
            "Supportive care: hydration and monitoring blood glucose and red blood cell counts."
        ],
        "risks": [
            "Cerebral malaria: swelling of the brain, seizures, coma, and permanent neurological damage.",
            "Severe anemia due to destruction of red blood cells.",
            "Acute Respiratory Distress Syndrome (ARDS).",
            "Organ failure: acute kidney failure, liver failure, or spleen rupture.",
            "Death, particularly in children and pregnant women, if not treated promptly."
        ],
        "prevention": [
            "Take preventive antimalarial prescription drugs (prophylaxis) when traveling to malaria-endemic regions.",
            "Prevent mosquito bites: use DEET insect repellent, sleep under insecticide-treated bed nets, and wear long clothing.",
            "Control mosquito populations by eliminating standing water and using indoor residual spraying."
        ]
    },
    "measles": {
        "title": "Measles",
        "url": "https://medlineplus.gov/measles.html",
        "overview": "Measles (rubeola) is a highly contagious, acute viral infection of the respiratory system. Before the widespread use of vaccines, measles was a major cause of childhood mortality.",
        "symptoms": [
            "High fever, cough, runny nose, and red, watery eyes (conjunctivitis)",
            "Koplik's spots: tiny white spots with bluish-white centers inside the mouth/cheeks",
            "A characteristic flat, red skin rash that begins on the face and hairline, then spreads downward to the neck, trunk, arms, and legs"
        ],
        "causes": [
            "Infection with the Measles virus.",
            "Highly contagious. Spreads through the air when an infected person coughs or sneezes. The virus can remain suspended in the air or on surfaces for up to 2 hours."
        ],
        "treatment": [
            "No specific antiviral therapy is available.",
            "Supportive care: bed rest, hydration, and acetaminophen for fever and pain.",
            "Vitamin A supplementation is recommended for children diagnosed with measles to reduce the risk of severe complications and blindness."
        ],
        "risks": [
            "Severe diarrhea and dehydration.",
            "Otitis media (middle ear infection) which can lead to permanent hearing loss.",
            "Severe bacterial pneumonia (the most common cause of measles-related death).",
            "Encephalitis (brain swelling), which can cause seizures, deafness, or mental disability.",
            "Pregnancy complications (preterm labor or low birth weight).",
            "Subacute Sclerosing Panencephalitis (SSPE): a rare, fatal degenerative disease of the central nervous system that develops years after the initial measles infection."
        ],
        "prevention": [
            "Vaccination with the Measles, Mumps, and Rubella (MMR) vaccine (two doses are 97% effective at preventing the infection).",
            "Isolate infected individuals immediately."
        ]
    },
    "migraine": {
        "title": "Migraine",
        "url": "https://medlineplus.gov/migraine.html",
        "overview": "A migraine is a chronic, neurological disorder characterized by recurrent, moderate-to-severe throbbing headaches. These headaches typically affect one side of the head, are pulsating in nature, and can last anywhere from 4 to 72 hours if untreated.",
        "symptoms": [
            "Intense throbbing or pulsating pain, usually on one side of the head",
            "Severe nausea and vomiting",
            "Extreme sensitivity to light (photophobia), sound (phonophobia), and sometimes smells",
            "Aura (occurring in about 25% of cases): transient visual disturbances (flashing lights, zig-zag lines, blind spots), numbness, tingling in the face or arm, or slurred speech before the headache begins",
            "Worsening pain with physical exertion (like walking or climbing stairs)"
        ],
        "causes": [
            "A complex neurological dysfunction involving temporary changes in chemicals, nerves, and blood vessels in the brain, highly linked to genetic predisposition.",
            "Triggers include hormonal fluctuations (menstruation in women), stress, sleep disturbances, bright lights, sensory overload, physical overexertion, weather changes, and specific food or drinks (aged cheeses, alcohol, excess caffeine, MSG).",
            "Non-contagious condition."
        ],
        "treatment": [
            "Abortive medications (taken at the first sign of a migraine): triptans (e.g., sumatriptan), NSAIDs (ibuprofen, naproxen), or combination pain relievers (aspirin/acetaminophen/caffeine).",
            "Preventive medications (taken daily to reduce frequency): beta-blockers, anticonvulsants (topiramate), tricyclic antidepressants, or CGRP monoclonal antibodies.",
            "Non-pharmacological therapies: biofeedback, cognitive behavioral therapy, acupuncture, and neuromodulation devices."
        ],
        "risks": [
            "Medication Overuse Headaches (rebound headaches) from taking abortive pain relievers too frequently (more than 2-3 days a week).",
            "Status Migrainosus: a severe, debilitating migraine attack that lasts longer than 72 hours.",
            "Slightly increased risk of ischemic stroke, particularly in women who experience migraines with aura and smoke or use combined oral contraceptives."
        ],
        "prevention": [
            "Keep a headache diary to track and identify personal triggers.",
            "Maintain a consistent daily schedule: eat regular meals, stay hydrated, exercise moderately, and sleep/wake at the same times.",
            "Practice stress-management techniques."
        ]
    },
    "peptic_ulcer": {
        "title": "Peptic Ulcer",
        "url": "https://medlineplus.gov/pepticulcer.html",
        "overview": "Peptic ulcers are open sores that develop on the inside lining of your stomach (gastric ulcers) and the upper part of your small intestine (duodenal ulcers). They occur when the protective mucous layer of the digestive tract is eroded by stomach acid.",
        "symptoms": [
            "Burning stomach pain, which is the most common symptom (often felt from the navel to the breastbone, typically worse when the stomach is empty or at night, and temporarily relieved by food or antacids)",
            "Bloating, burping, or feeling of fullness",
            "Nausea and vomiting (sometimes vomiting blood or coffee-ground-like material)",
            "Dark, tarry blood in stools",
            "Unexplained weight loss or loss of appetite"
        ],
        "causes": [
            "Infection with the bacterium Helicobacter pylori (H. pylori), which causes inflammation and weakens the protective mucosal lining.",
            "Long-term, regular use of nonsteroidal anti-inflammatory drugs (NSAIDs) such as ibuprofen, naproxen, and aspirin, which inhibit prostaglandins that protect stomach lining.",
            "Non-contagious condition (although H. pylori can be transmitted through close contact or contaminated food/water)."
        ],
        "treatment": [
            "Triple or quadruple therapy for H. pylori: a combination of two antibiotics (e.g., amoxicillin, clarithromycin) and a proton pump inhibitor (PPI).",
            "Acid-reducing medications: PPIs (e.g., omeprazole) or H2 blockers (e.g., famotidine) to allow the ulcer to heal.",
            "Antacids to neutralize stomach acid for quick pain relief.",
            "Discontinuing or strictly limiting the use of NSAIDs."
        ],
        "risks": [
            "Internal bleeding: can be slow and lead to anemia, or acute and life-threatening (requiring endoscopy or surgery).",
            "Perforation: a hole worn through the stomach or intestinal wall, allowing gastric contents to leak into the abdominal cavity, causing severe peritonitis (emergency infection).",
            "Obstruction: scar tissue blocking the passage of food through the digestive tract."
        ],
        "prevention": [
            "Limit the use of NSAIDs; use acetaminophen for pain relief when possible, or take NSAIDs with food or acid-blocking medication.",
            "Wash hands regularly with soap and water to reduce the risk of H. pylori transmission.",
            "Avoid smoking and limit alcohol intake, as both irritate the digestive lining and delay ulcer healing."
        ]
    },
    "pneumonia": {
        "title": "Pneumonia",
        "url": "https://medlineplus.gov/pneumonia.html",
        "overview": "Pneumonia is an infection that inflames the microscopic air sacs (alveoli) in one or both lungs. The infected air sacs can fill with inflammatory fluid or pus, compromising oxygen exchange.",
        "symptoms": [
            "Cough that often produces green, yellow, or rusty/bloody mucus (sputum)",
            "Fever, sweating, and shaking chills",
            "Shortness of breath or rapid, shallow breathing",
            "Sharp or stabbing chest pain that worsens when breathing deeply or coughing",
            "Loss of appetite, low energy, and fatigue",
            "Confusion or lower-than-normal body temperature (especially in adults aged 65 and older)"
        ],
        "causes": [
            "Bacterial infections, most commonly Streptococcus pneumoniae (pneumococcus).",
            "Viral infections, including Influenza, COVID-19, and Respiratory Syncytial Virus (RSV).",
            "Fungal infections (more common in individuals with compromised immune systems).",
            "Viral and bacterial pneumonias can be contagious through inhalation of respiratory droplets from coughing or sneezing."
        ],
        "treatment": [
            "Antibiotics for bacterial pneumonia (critical to finish the entire prescription).",
            "Antivirals for viral pneumonias.",
            "Supportive care: rest, drinking plenty of fluids, and taking fever-reducing/pain-relieving medications.",
            "Hospitalization, supplemental oxygen, and intravenous fluids/medications for severe cases."
        ],
        "risks": [
            "Bacteremia and septic shock: the infection spreads from the lungs to the bloodstream, causing systemic organ failure.",
            "Acute Respiratory Distress Syndrome (ARDS) and respiratory failure requiring mechanical ventilation.",
            "Pleural effusion: fluid buildup in the thin space between tissue layers lining the lungs and chest cavity, which may require surgical drainage.",
            "Lung abscess: a localized cavity of pus forming within the lung tissue."
        ],
        "prevention": [
            "Get vaccinated: receive the pneumococcal vaccine, annual flu vaccine, and COVID-19 vaccines.",
            "Avoid smoking, which damages the lungs' natural defense mechanisms against infections.",
            "Practice good hand hygiene and avoid close contact with individuals who are sick."
        ]
    },
    "psoriasis": {
        "title": "Psoriasis",
        "url": "https://medlineplus.gov/psoriasis.html",
        "overview": "Psoriasis is a chronic, non-contagious autoimmune skin disease. It causes skin cells to multiply up to 10 times faster than normal, leading to a rapid buildup of cells on the skin surface. This accumulation forms thick, red, itchy patches covered with silvery scales.",
        "symptoms": [
            "Red patches of skin covered with thick, silvery scales (plaques, most commonly on elbows, knees, scalp, and lower back)",
            "Dry, cracked skin that may itch, sting, burn, or bleed",
            "Severe itching or soreness on plaque sites",
            "Thickened, pitted, or ridged fingernails and fingernails separating from the nail bed",
            "Swollen, stiff, and painful joints (psoriatic arthritis)"
        ],
        "causes": [
            "An autoimmune dysfunction where the body's T-cells mistakenly attack healthy skin cells, triggering rapid skin cell turnover, heavily influenced by genetics.",
            "Common triggers that flare symptoms include skin injuries (cuts, severe sunburn), infections (like strep throat), emotional stress, cold/dry weather, smoking, and certain medications.",
            "Non-contagious condition."
        ],
        "treatment": [
            "Topical therapies: corticosteroid creams, salicylic acid ointments, coal tar, and synthetic vitamin D analogues.",
            "Phototherapy: exposing the skin to controlled medical ultraviolet (UV) light under doctor supervision.",
            "Systemic oral medications (methotrexate, cyclosporine) or injectables/biologics that target specific parts of the immune system for moderate-to-severe cases."
        ],
        "risks": [
            "Psoriatic Arthritis: a chronic inflammatory arthritis that affects joints, causing pain, stiffness, and permanent joint damage in up to 30% of psoriasis patients.",
            "Increased risk of metabolic syndrome, obesity, type 2 diabetes, and cardiovascular diseases (heart attack, stroke).",
            "Social anxiety, low self-esteem, depression, and social isolation due to skin appearance."
        ],
        "prevention": [
            "Cannot be prevented. Prevent flares by keeping skin moisturized, avoiding skin injuries, managing stress, quitting smoking, and avoiding triggers."
        ]
    },
    "sinusitis": {
        "title": "Sinusitis",
        "url": "https://medlineplus.gov/sinusitis.html",
        "overview": "Sinusitis is the inflammation or swelling of the tissue lining the sinuses, which are four pairs of hollow, air-filled cavities in the facial bones around the nose. When sinuses become blocked and filled with fluid, pathogens can grow and cause an infection.",
        "symptoms": [
            "Thick, discolored nasal discharge (yellow or green) or post-nasal drip (fluid draining down the throat)",
            "Nasal congestion or blockage, making breathing through the nose difficult",
            "Facial pain, pressure, swelling, or tenderness around the eyes, cheeks, nose, or forehead (worsens when bending over)",
            "Headache, ear pressure, or dental pain in the upper jaw",
            "Reduced sense of smell and taste",
            "Cough, sore throat, bad breath (halitosis), and fatigue"
        ],
        "causes": [
            "Often begins as a viral upper respiratory infection (common cold) that causes nasal passages to swell, blocking sinus drainage.",
            "Allergies (allergic rhinitis), nasal polyps, or a deviated nasal septum.",
            "Secondary bacterial infection (often Streptococcus pneumoniae or Haemophilus influenzae) in fluid-filled sinuses.",
            "Viral sinusitis is contagious (spreads like a cold); bacterial sinusitis is not directly contagious."
        ],
        "treatment": [
            "Supportive care: rest, drinking plenty of fluids, and applying warm compresses to the face.",
            "Nasal saline irrigation (using a neti pot or nasal spray) to flush out mucus and irritants.",
            "Over-the-counter decongestants (limit nasal spray use to 3 consecutive days to prevent rebound congestion / rhinitis medicamentosa).",
            "Prescription corticosteroid nasal sprays to reduce sinus inflammation.",
            "Antibiotics are only prescribed if a bacterial infection is suspected (symptoms lasting over 10 days without improvement, or worsening significantly after starting to improve)."
        ],
        "risks": [
            "Chronic Sinusitis: sinus inflammation that persists for longer than 12 weeks despite treatment.",
            "Spread of infection: can spread to the eye socket (orbital cellulitis), causing vision changes or blindness, or to the brain (meningitis or brain abscess), which are life-threatening emergencies."
        ],
        "prevention": [
            "Practice good hand hygiene and avoid close contact with individuals who have colds.",
            "Manage allergies effectively under medical supervision.",
            "Use a humidifier in your home to keep nasal passages moist.",
            "Avoid exposure to tobacco smoke and other air pollutants."
        ]
    },
    "tuberculosis": {
        "title": "Tuberculosis",
        "url": "https://medlineplus.gov/tuberculosis.html",
        "overview": "Tuberculosis (TB) is a serious, infectious disease caused by Mycobacterium tuberculosis bacteria. It primarily attacks the lungs (pulmonary TB) but can also spread to other organs (kidneys, spine, brain). TB exists in two states: Latent TB infection (inactive bacteria, asymptomatic, non-contagious) and Active TB disease (active bacteria, symptomatic, highly contagious).",
        "symptoms": [
            "A persistent, chronic cough that lasts three weeks or more",
            "Coughing up blood or sputum (hemoptysis)",
            "Chest pain, especially when breathing deeply or coughing",
            "Unexplained weight loss and loss of appetite",
            "Fatigue and generalized weakness",
            "Persistent low-grade fever and shaking chills",
            "Drenching night sweats"
        ],
        "causes": [
            "Infection with Mycobacterium tuberculosis bacteria.",
            "Highly contagious in its active state. Spreads from person to person through microscopic airborne droplets when someone with active pulmonary TB coughs, sneezes, speaks, sings, or laughs. Latent TB is non-contagious."
        ],
        "treatment": [
            "Latent TB: treated with a short course of a single antibiotic (such as isoniazid or rifampin) for 3-9 months to prevent activation.",
            "Active TB: requires a strict regimen of multiple antibiotics (typically isoniazid, rifampin, ethambutol, and pyrazinamide) for 6 to 9 months.",
            "**Critical compliance warning:** Patients must take all doses exactly as prescribed. Stopping early or skipping doses can cause the bacteria to become resistant to the drugs, leading to multi-drug resistant TB (MDR-TB), which is much harder and more expensive to treat."
        ],
        "risks": [
            "Untreated active TB is fatal.",
            "Permanent lung damage and respiratory failure.",
            "Meningitis (inflammation of brain membranes) if TB spreads to the central nervous system.",
            "Spinal pain, joint damage (Pott's disease), or liver and kidney dysfunction from systemic spread."
        ],
        "prevention": [
            "Early screening, diagnosis, and treatment of latent TB infections.",
            "Use of respiratory isolation in hospitals for active TB cases until confirmed non-infectious.",
            "Bacille Calmette-Guerin (BCG) vaccine: used in countries with high TB prevalence (not routinely recommended in the U.S. due to low risk and interference with skin tests)."
        ]
    },
    "typhoid_fever": {
        "title": "Typhoid Fever",
        "url": "https://medlineplus.gov/salmonellainfections.html",
        "overview": "Typhoid fever is a life-threatening systemic infection caused by the bacterium Salmonella enterica serotype Typhi. It is common in parts of the world with poor sanitation and lack of clean water.",
        "symptoms": [
            "High, prolonged fever (103°F to 104°F or 39°C to 40°C) that rises gradually",
            "Extreme fatigue, weakness, and body aches",
            "Severe abdominal pain, constipation, or diarrhea",
            "Headache and dry cough",
            "A rash of flat, rose-colored spots ('rose spots') on the chest or abdomen",
            "Enlargement of the liver or spleen (hepatosplenomegaly)"
        ],
        "causes": [
            "Infection with the bacterium Salmonella Typhi.",
            "Highly contagious. Transmitted via the fecal-oral route through consumption of food or water contaminated with the feces or urine of an infected person or chronic carrier."
        ],
        "treatment": [
            "Prompt treatment with prescription antibiotics (such as ciprofloxacin, ceftriaxone, or azithromycin).",
            "Rehydration therapy (fluid replacement) to prevent severe dehydration.",
            "Hospitalization and IV antibiotics for severe cases with complications."
        ],
        "risks": [
            "Intestinal perforation (a tear in the bowel leading to severe abdominal infection / peritonitis, which is a life-threatening surgical emergency).",
            "Severe gastrointestinal bleeding.",
            "Myocarditis (inflammation of the heart muscle).",
            "Death in up to 20% of untreated cases."
        ],
        "prevention": [
            "Access to clean water, proper sanitation, and food hygiene.",
            "Vaccination (oral or injectable typhoid vaccines) before traveling to endemic regions.",
            "Follow strict food and water safety precautions when traveling: 'boil it, cook it, peel it, or forget it'."
        ]
    },
    "urinary_tract_infection": {
        "title": "Urinary Tract Infection",
        "url": "https://medlineplus.gov/urinarytractinfections.html",
        "overview": "A Urinary Tract Infection (UTI) is an infection in any part of the urinary system (kidneys, ureters, bladder, or urethra). Most infections occur in the lower urinary tract (the bladder and urethra).",
        "symptoms": [
            "A strong, persistent urge to urinate",
            "A burning or stinging sensation when urinating (dysuria)",
            "Passing frequent, small amounts of urine",
            "Cloudy, dark, or strong-smelling urine",
            "Pink, red, or cola-colored urine (hematuria, indicating blood in urine)",
            "Pelvic pain in women (especially in the center of the pelvis and around the pubic bone)",
            "Fever, chills, and lower back/flank pain (if infection spreads to kidneys)"
        ],
        "causes": [
            "Bacteria entering the urinary tract through the urethra and multiplying in the bladder, most commonly Escherichia coli (E. coli) from the GI tract.",
            "Risk factors include female anatomy (shorter urethra), sexual activity, certain types of birth control (diaphragms, spermicides), menopause, and urinary tract blockages.",
            "Non-contagious condition."
        ],
        "treatment": [
            "Prescription antibiotics are the standard, effective treatment (e.g., nitrofurantoin, sulfamethoxazole-trimethoprim).",
            "Urinary analgesics (like phenazopyridine) to relieve localized burning and pain.",
            "Increased water intake to flush out bacteria."
        ],
        "risks": [
            "Recurrent infections, particularly in women.",
            "Permanent kidney damage (chronic kidney disease) or kidney infection (pyelonephritis) if left untreated.",
            "Sepsis (systemic inflammatory response), which can be life-threatening, particularly in elderly or immunocompromised patients."
        ],
        "prevention": [
            "Drink plenty of water to help flush out the urinary tract.",
            "Wipe from front to back after urinating or bowel movements to prevent bacteria from spreading to the urethra.",
            "Urinate shortly after sexual intercourse.",
            "Avoid irritating feminine products (bubble baths, deodorant sprays) in the genital area."
        ]
    }
}

DATA_DIR = "data/diseases"

def main():
    print("Starting diseases data update script...")
    os.makedirs(DATA_DIR, exist_ok=True)
    
    for filename, data in DISEASES_DATA.items():
        filepath = os.path.join(DATA_DIR, f"{filename}.md")
        
        # Build Markdown content
        content = f"# {data['title']}\n\n"
        content += f"**Source:** [MedlinePlus]({data['url']})\n\n"
        content += f"## Overview\n{data['overview']}\n\n"
        
        content += "## Symptoms\n"
        for sym in data['symptoms']:
            content += f"- {sym}\n"
        content += "\n"
        
        content += "## Causes and Transmission\n"
        for cause in data['causes']:
            content += f"- {cause}\n"
        content += "\n"
        
        content += "## Treatment and Management\n"
        for treat in data['treatment']:
            content += f"- {treat}\n"
        content += "\n"
        
        content += "## Possible Risks and Complications\n"
        for risk in data['risks']:
            content += f"- {risk}\n"
        content += "\n"
        
        content += "## Prevention\n"
        for prev in data['prevention']:
            content += f"- {prev}\n"
        
        # Write to file
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        
        print(f"Updated: {filepath}")
        
    print("Finished updating all diseases files.")

if __name__ == "__main__":
    main()
