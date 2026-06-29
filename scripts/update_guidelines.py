import os

GUIDELINES_DATA = {
    "alcohol_consumption": {
        "title": "Alcohol Consumption Guidelines",
        "url": "https://medlineplus.gov/alcohol.html",
        "overview": "Alcohol consumption guidelines provide recommendations to help individuals make informed decisions about drinking. While moderate consumption is defined for healthy adults, excessive drinking poses significant short-term and long-term risks to physical and mental health. Some individuals should avoid alcohol entirely.",
        "recommendations": [
            "Moderate drinking is defined as up to 1 standard drink per day for women and up to 2 standard drinks per day for men.",
            "A standard drink contains roughly 14 grams of pure alcohol, which is equivalent to:",
            "  - 12 ounces of regular beer (typically about 5% alcohol by volume / ABV)",
            "  - 5 ounces of wine (typically about 12% ABV)",
            "  - 1.5 ounces of 80-proof distilled spirits (about 40% ABV)",
            "Avoid alcohol completely if you are pregnant or trying to become pregnant, under the legal drinking age of 21, taking medications that interact with alcohol, or recovering from an alcohol use disorder.",
            "Do not consume alcohol if you plan to drive, operate machinery, or participate in activities requiring coordination and attention."
        ],
        "benefits": [
            "Reduces the risk of alcohol use disorders and dependency.",
            "Lowers the risk of liver disease (such as fatty liver or cirrhosis), pancreatitis, and cardiovascular damage.",
            "Reduces the likelihood of accidents, injuries, and violence associated with intoxication.",
            "Supports better sleep quality and cognitive clarity."
        ],
        "obstacles": [
            "**Social Pressure:** Drinking is often a central part of social events. *How to overcome:* Decide on your limit before arriving, hold a non-alcoholic beverage (like club soda with lime), or confidently decline drinks.",
            "**Stress Relief:** Using alcohol to unwind after a stressful day. *How to overcome:* Replace alcohol with healthy stress-relief alternatives, such as physical exercise, a warm bath, or practicing deep breathing."
        ],
        "safety": [
            "Never mix alcohol with prescription or over-the-counter medications, particularly pain relievers (like acetaminophen, which increases liver risk; or NSAIDs, which increase stomach bleeding), antihistamines, or sedatives.",
            "Binge drinking (defined as 4 or more drinks for women, or 5 or more drinks for men in about 2 hours) is highly dangerous and increases the risk of alcohol poisoning."
        ]
    },
    "blood_pressure_management": {
        "title": "Blood Pressure Management Guidelines",
        "url": "https://medlineplus.gov/howtopreventhighbloodpressure.html",
        "overview": "Blood pressure management guidelines focus on maintaining healthy blood pressure levels (ideally below 120/80 mmHg) through lifestyle modifications. Preventing and managing high blood pressure (hypertension) is crucial for reducing the risk of cardiovascular events and organ damage.",
        "recommendations": [
            "Follow a heart-healthy diet, such as the Dietary Approaches to Stop Hypertension (DASH) eating plan, which emphasizes fruits, vegetables, whole grains, and low-fat dairy.",
            "Reduce sodium (salt) intake to less than 2,300 mg per day (an ideal limit is 1,500 mg per day for most adults).",
            "Engage in at least 150 minutes of moderate-intensity aerobic physical activity (such as brisk walking) per week.",
            "Maintain a healthy weight; even a small weight loss of 5-10 pounds can help reduce blood pressure.",
            "Limit alcohol consumption and avoid smoking or exposure to secondhand tobacco smoke.",
            "Manage stress through healthy coping mechanisms."
        ],
        "benefits": [
            "Significantly reduces the risk of stroke, heart attack, and heart failure.",
            "Prevents damage to the kidneys and lowers the risk of chronic kidney disease.",
            "Protects the arteries from becoming stiff and narrow (atherosclerosis).",
            "Helps preserve cognitive function and lowers the risk of vascular dementia."
        ],
        "obstacles": [
            "**High Sodium in Packaged/Restaurant Foods:** It can be hard to limit sodium when eating out. *How to overcome:* Read nutrition labels, ask for meals to be prepared without added salt, cook more meals at home using fresh herbs and spices instead of salt.",
            "**Sedentary Work Habits:** Long hours sitting at a desk. *How to overcome:* Set an hourly alarm to stand and stretch, take a 10-minute walk during lunch, or use a standing desk."
        ],
        "safety": [
            "If you are diagnosed with high blood pressure, monitor your readings at home regularly and keep a log for your doctor.",
            "Never stop taking prescribed blood pressure medications suddenly or adjust your dosage without consulting your healthcare provider."
        ]
    },
    "child_nutrition": {
        "title": "Child Nutrition Guidelines",
        "url": "https://medlineplus.gov/childnutrition.html",
        "overview": "Child nutrition guidelines provide dietary recommendations to ensure infants, toddlers, and children receive the balanced nutrients required for physical growth, immune support, and cognitive development. Developing healthy eating habits early in life lays the foundation for lifelong wellness.",
        "recommendations": [
            "Offer a variety of nutrient-dense foods, including fresh fruits, vegetables, whole grains, lean proteins (poultry, fish, beans), and low-fat dairy or fortified alternatives.",
            "Limit foods high in added sugars, sodium, and saturated/trans fats (such as processed snacks, candy, and fast food).",
            "Encourage drinking water or plain milk. Avoid sugary sodas, sports drinks, and limit fruit juices (even 100% juice should be limited to 4-6 ounces daily for young children).",
            "Provide appropriate portion sizes tailored to the child's age, growth rate, and physical activity level.",
            "Ensure infants receive breast milk or iron-fortified formula for the first year, introducing solid foods around 6 months."
        ],
        "benefits": [
            "Supports normal growth of bones, muscles, and organs.",
            "Enhances cognitive development, memory, and concentration in school.",
            "Strengthens the immune system to fight off common childhood infections.",
            "Reduces the risk of childhood obesity, tooth decay, and chronic conditions like type 2 diabetes later in life."
        ],
        "obstacles": [
            "**Picky Eating:** Children refusing to eat vegetables or new foods. *How to overcome:* Involve children in meal planning and preparation, offer new foods multiple times (it can take 10+ tries for a child to accept a new taste), and avoid forcing them to clean their plates.",
            "**Busy Schedules:** Relying on convenience foods. *How to overcome:* Keep healthy, easy-to-grab snacks available (such as sliced fruit, baby carrots, or low-fat yogurt) and prep meals on weekends."
        ],
        "safety": [
            "Be vigilant about choking hazards for toddlers and infants (e.g., whole grapes, hot dog rounds, nuts, popcorn, and hard candies; cut food into small, manageable pieces).",
            "Consult a pediatrician if you suspect your child has food allergies or if you have concerns about their weight or growth curve."
        ]
    },
    "diabetes_management": {
        "title": "Diabetes Management Guidelines",
        "url": "https://medlineplus.gov/diabetesandpregnancy.html",
        "overview": "Diabetes management guidelines provide essential practices for individuals diagnosed with Type 1 or Type 2 diabetes to maintain blood glucose levels within a target range. Effective management is key to preventing serious, long-term health complications.",
        "recommendations": [
            "Monitor blood glucose levels regularly using a blood glucose meter or continuous glucose monitor (CGM) as recommended by your doctor.",
            "Follow a balanced meal plan that focuses on consistent carbohydrate intake, high-fiber foods (vegetables, whole grains), and lean proteins, while limiting refined sugars.",
            "Engage in regular physical activity, aiming for at least 150 minutes of moderate exercise per week, to help lower blood glucose and improve insulin sensitivity.",
            "Take prescribed diabetes medications (oral drugs or insulin) exactly as directed by your healthcare team.",
            "Attend regular checkups, including HbA1c tests, kidney function tests, cholesterol checks, and annual eye exams."
        ],
        "benefits": [
            "Lowers the risk of cardiovascular diseases, heart attacks, and strokes.",
            "Prevents or delays diabetic neuropathy (nerve damage, especially in the feet).",
            "Protects kidney function (preventing diabetic nephropathy) and eye health (preventing diabetic retinopathy).",
            "Improves daily energy levels and overall well-being."
        ],
        "obstacles": [
            "**Complexity of Management:** Tracking blood sugar, diet, and medications can feel overwhelming. *How to overcome:* Use mobile apps or logbooks, use pill organizers, and work closely with a Certified Diabetes Care and Education Specialist (CDCES).",
            "**Social Dining:** Managing food choices when eating out. *How to overcome:* Review menus online beforehand, choose grilled options, and substitute starchy sides with non-starchy vegetables."
        ],
        "safety": [
            "Understand the symptoms of hypoglycemia (shaking, sweating, confusion, dizziness) and always carry a fast-acting carbohydrate source (glucose tablets or juice).",
            "Perform daily foot inspections to check for cuts, sores, blisters, or redness, as reduced blood flow and nerve damage can prevent healing and lead to severe infections."
        ]
    },
    "hand_hygiene": {
        "title": "Hand Hygiene Guidelines",
        "url": "https://medlineplus.gov/germsandhygiene.html",
        "overview": "Hand hygiene guidelines describe the most effective techniques for keeping hands clean to prevent the transmission of disease-causing pathogens, bacteria, and viruses. Hand hygiene is the single most important practice in reducing the spread of infections.",
        "recommendations": [
            "Wash hands with clean, running water (warm or cold) and apply soap.",
            "Lather hands by rubbing them together vigorously. Scrub all surfaces of the hands, including the backs of the hands, between the fingers, and under the fingernails.",
            "Scrub hands for at least 20 seconds (the time it takes to hum the 'Happy Birthday' song twice).",
            "Rinse hands thoroughly under running water and dry them with a clean paper towel or air dry.",
            "Use an alcohol-based hand sanitizer that contains at least 60% alcohol if soap and water are not immediately available, rubbing it over all surfaces of the hands until dry."
        ],
        "benefits": [
            "Significantly reduces the risk of respiratory illnesses, such as flu, common colds, and COVID-19.",
            "Prevents foodborne illnesses and diarrheal diseases by eliminating pathogens before eating or food prep.",
            "Protects vulnerable populations, including infants, the elderly, and immunocompromised individuals, from severe infections."
        ],
        "obstacles": [
            "**Dry, Irritated Skin:** Frequent handwashing can cause skin breakdown. *How to overcome:* Use mild, moisturizing soaps, dry hands gently, and apply a fragrance-free moisturizing hand cream immediately after drying.",
            "**Lack of Access to Sink:** Being away from running water. *How to overcome:* Carry pocket-sized hand sanitizer or sanitizing wipes in your bag or car for convenient use."
        ],
        "safety": [
            "Hand sanitizers are not as effective when hands are visibly dirty, greasy, or contaminated with chemicals; use soap and water in these situations.",
            "Hand sanitizer does not eliminate all types of germs (e.g., Norovirus or C. difficile); washing with soap and water is preferred for these pathogens."
        ]
    },
    "healthy_aging": {
        "title": "Healthy Aging Guidelines",
        "url": "https://medlineplus.gov/healthyaging.html",
        "overview": "Healthy aging guidelines focus on lifestyle adjustments and preventive healthcare practices that support physical health, cognitive function, independence, and overall quality of life as individuals age.",
        "recommendations": [
            "Eat a nutrient-dense diet rich in fiber, calcium, and Vitamin D, while limiting sodium and saturated fats.",
            "Engage in regular physical activity, combining aerobic exercise with strength, balance, and flexibility training to prevent muscle loss and falls.",
            "Stay up to date on preventive checkups, eye exams, dental visits, and vaccines (such as shingles, pneumonia, and flu shots).",
            "Keep your mind active by learning new skills, reading, doing puzzles, or engaging in hobbies.",
            "Maintain strong social connections with family, friends, or community organizations to support emotional health."
        ],
        "benefits": [
            "Preserves mobility, muscle mass, and bone density, reducing the risk of fractures.",
            "Lowers the risk of chronic conditions such as heart disease, hypertension, and type 2 diabetes.",
            "Helps slow or prevent cognitive decline and supports mental sharpness.",
            "Reduces the risk of depression and anxiety in older adults."
        ],
        "obstacles": [
            "**Fear of Falling:** Avoiding exercise due to balance concerns. *How to overcome:* Participate in supervised exercise classes, practice balance exercises (like Tai Chi), and make home safety modifications (remove tripping hazards, install grab bars).",
            "**Social Isolation:** Feeling lonely due to retirement or moving. *How to overcome:* Volunteer, join local senior centers, take classes, or use video calls to stay in touch with family."
        ],
        "safety": [
            "Review all medications regularly with your doctor or pharmacist to manage potential side effects, interactions, or risks of dizziness that could lead to falls.",
            "Consult a doctor before starting a new, vigorous physical exercise program if you have been sedentary."
        ]
    },
    "healthy_diet": {
        "title": "Healthy Diet Guidelines",
        "url": "https://medlineplus.gov/nutrition.html",
        "overview": "Healthy diet guidelines emphasize eating a balanced variety of nutrient-rich foods to provide the body with essential vitamins, minerals, and energy. A healthy diet supports all bodily systems, helps maintain a healthy weight, and protects against chronic illnesses.",
        "recommendations": [
            "Make half of your plate fruits and vegetables, choosing a variety of colors to maximize nutrient intake.",
            "Choose whole grains (such as whole wheat bread, brown rice, oatmeal, or quinoa) over refined grains.",
            "Incorporate lean protein sources, including poultry, fish, beans, lentils, nuts, seeds, and tofu.",
            "Limit intake of saturated fats, trans fats, added sugars, and sodium.",
            "Drink plenty of water and limit sugary beverages, fruit juices, and alcohol.",
            "Practice portion control and eat mindfully, paying attention to hunger and fullness cues."
        ],
        "benefits": [
            "Lowers the risk of chronic conditions, including heart disease, type 2 diabetes, high blood pressure, and several cancers.",
            "Supports healthy digestion and promotes a gut microbiome.",
            "Helps achieve and maintain a healthy body weight.",
            "Improves daily energy levels, mood, and sleep quality."
        ],
        "obstacles": [
            "**Convenience of Processed Foods:** Choosing fast food due to lack of time. *How to overcome:* Practice meal planning and batch cooking on weekends, keep healthy convenience foods (like frozen vegetables or canned beans) stocked, and carry portable snacks like nuts or fruit.",
            "**Conflicting Nutritional Advice:** Feeling confused by diet trends. *How to overcome:* Focus on basic, evidence-based principles of whole foods and balanced meals, avoiding extreme diets that eliminate entire food groups."
        ],
        "safety": [
            "Consult a doctor or registered dietitian if you have specific medical conditions (like kidney disease or celiac disease) that require therapeutic dietary modifications.",
            "Avoid rapid weight-loss diets or supplements that promise quick results without lifestyle changes, as they can cause nutritional deficiencies."
        ]
    },
    "heart_health": {
        "title": "Heart Health Guidelines",
        "url": "https://medlineplus.gov/heartdiseases.html",
        "overview": "Heart health guidelines focus on primary prevention strategies to protect the cardiovascular system. Maintaining a healthy heart involves managing risk factors such as high blood pressure, high cholesterol, and chronic stress through lifestyle choices.",
        "recommendations": [
            "Eat a heart-healthy diet low in saturated fats, trans fats, and sodium, and high in soluble fiber and omega-3 fatty acids (found in fish, flaxseeds, and walnuts).",
            "Engage in at least 150 minutes of moderate-intensity aerobic exercise (e.g., brisk walking, swimming) per week.",
            "Quit smoking and avoid exposure to secondhand tobacco smoke.",
            "Maintain healthy blood pressure, cholesterol, and blood glucose levels through regular checkups.",
            "Limit alcohol intake and manage stress using healthy coping mechanisms."
        ],
        "benefits": [
            "Prevents plaque buildup in the arteries (atherosclerosis), reducing heart attack risk.",
            "Lowers resting blood pressure and strengthens the heart muscle.",
            "Improves blood circulation and overall physical stamina.",
            "Significantly decreases the risk of cardiovascular disease and stroke."
        ],
        "obstacles": [
            "**Difficulty Quitting Smoking:** Nicotine is highly addictive. *How to overcome:* Consult a doctor about nicotine replacement therapy (patches, gum) or smoking cessation prescription medications, and join support programs.",
            "**Exercise Time Constraints:** Busy daily schedules. *How to overcome:* Break physical activity into shorter sessions, such as three 10-minute walks per day, which still provide heart benefits."
        ],
        "safety": [
            "Get emergency medical help immediately if you experience symptoms of a heart attack: crushing chest pain, pain radiating to the neck/jaw/arm, shortness of breath, sudden sweating, or dizziness.",
            "Consult a doctor before starting a new exercise regimen if you have pre-existing cardiovascular conditions."
        ]
    },
    "hydration": {
        "title": "Hydration Guidelines",
        "url": "https://medlineplus.gov/nutritionalsupport.html",
        "overview": "Hydration guidelines outline the importance of maintaining proper fluid balance in the body. Adequate daily fluid intake is essential for digestion, joint lubrication, waste elimination, skin health, and regulating body temperature.",
        "recommendations": [
            "Drink fluids throughout the day. While individual needs vary, general guidelines suggest a daily fluid intake (from beverages and food) of about:",
            "  - 8 to 11 cups (approx. 2 to 2.7 liters) for healthy adult women.",
            "  - 11 to 15 cups (approx. 2.7 to 3.7 liters) for healthy adult men.",
            "Increase fluid intake in hot weather, high humidity, high altitudes, or during intense physical exercise.",
            "Choose water as your primary beverage. Limit sugary drinks, sodas, and excessive caffeine or alcohol, which can have diuretic effects.",
            "Monitor hydration levels by checking urine color: pale, straw-like yellow indicates good hydration; dark yellow or amber suggests dehydration."
        ],
        "benefits": [
            "Prevents dehydration, which causes fatigue, headaches, dry skin, and muscle cramps.",
            "Supports kidney function and reduces the risk of kidney stones and urinary tract infections.",
            "Aids digestion, helps prevent constipation, and absorbs nutrients.",
            "Enhances cognitive function, concentration, and physical performance."
        ],
        "obstacles": [
            "**Forgetting to Drink Water:** Getting distracted by work or daily tasks. *How to overcome:* Keep a reusable water bottle at your desk or in your bag, set alarms or use phone hydration tracking apps, and drink a glass of water first thing in the morning.",
            "**Bland Taste of Water:** Preferring flavored drinks. *How to overcome:* Infuse water with natural flavors by adding fresh slices of lemon, lime, cucumber, strawberries, or mint leaves."
        ],
        "safety": [
            "Avoid drinking excessive amounts of water in a short period, which can cause a dangerous, low-sodium condition called hyponatremia (water intoxication).",
            "Individuals with certain medical conditions, such as congestive heart failure or end-stage kidney disease, must follow specific fluid restriction guidelines provided by their doctor."
        ]
    },
    "mental_well-being": {
        "title": "Mental Well-Being Guidelines",
        "url": "https://medlineplus.gov/olderadultmentalhealth.html",
        "overview": "Mental well-being guidelines offer strategies to support emotional resilience, manage stress, build positive relationships, and maintain psychological wellness. Taking care of mental health is just as important as maintaining physical health.",
        "recommendations": [
            "Practice regular physical exercise, which releases endorphins and reduces stress hormones like cortisol.",
            "Prioritize adequate, high-quality sleep (7-9 hours nightly for adults) to support brain health and emotional regulation.",
            "Stay socially connected with family, friends, or community groups to prevent isolation.",
            "Incorporate mindfulness, meditation, or deep breathing techniques into your daily routine.",
            "Set healthy boundaries in your personal and professional life to prevent burnout.",
            "Limit consumption of alcohol, caffeine, and recreational substances, which can alter mood and increase anxiety."
        ],
        "benefits": [
            "Reduces the risk and severity of anxiety and clinical depression.",
            "Enhances emotional resilience, helping you cope with life's daily challenges.",
            "Improves cognitive function, memory, concentration, and focus.",
            "Improves physical health, including lower blood pressure and a stronger immune system."
        ],
        "obstacles": [
            "**Mental Health Stigma:** Feeling embarrassed or weak for seeking help. *How to overcome:* Recognize that mental health is a core part of physical health. Talk openly with a primary care doctor, who can provide resources.",
            "**Chronic Stress:** Feeling like there is no time for self-care. *How to overcome:* Start with tiny habits—just 5 minutes of quiet breathing, a short walk outside, or writing down three things you are grateful for each day."
        ],
        "safety": [
            "If you experience persistent feelings of hopelessness, severe anxiety, changes in sleep/appetite, or thoughts of self-harm, seek help immediately from a healthcare professional.",
            "In the U.S., you can call or text 988 to reach the Suicide & Crisis Lifeline, providing free, confidential, 24/7 support."
        ]
    },
    "oral_hygiene": {
        "title": "Oral Hygiene Guidelines",
        "url": "https://medlineplus.gov/dentalhealth.html",
        "overview": "Oral hygiene guidelines focus on keeping the teeth, gums, and mouth clean and healthy. Proper oral care is essential for preventing tooth decay, gum disease, and bad breath, and contributes directly to overall systemic health.",
        "recommendations": [
            "Brush your teeth thoroughly at least twice a day using a soft-bristled toothbrush and fluoride toothpaste.",
            "Floss daily to remove plaque, bacteria, and food particles from areas a toothbrush cannot reach.",
            "Use an antimicrobial or fluoride mouthwash to help reduce plaque and prevent cavities.",
            "Limit consumption of sugary foods, sticky candies, and acidic beverages (like soda or citrus juices) that erode enamel.",
            "Schedule professional dental cleanings and checkups twice a year.",
            "Replace your toothbrush or toothbrush head every 3 to 4 months, or sooner if the bristles are frayed."
        ],
        "benefits": [
            "Prevents dental caries (cavities) and tooth loss.",
            "Prevents gingivitis (early gum inflammation) and periodontitis (severe gum disease that damages bone).",
            "Eliminates bad breath (halitosis) by reducing oral bacteria.",
            "Reduces systemic inflammation; poor oral health is linked to an increased risk of heart disease, stroke, and poorly controlled diabetes."
        ],
        "obstacles": [
            "**Forgetting to Floss:** Flossing feels like a tedious extra step. *How to overcome:* Try using pre-threaded floss picks, interdental brushes, or a water flosser, and floss while watching TV or reading to build the habit.",
            "**Dental Anxiety:** Avoiding the dentist due to fear or discomfort. *How to overcome:* Communicate your fears with your dental team, ask about sedation or distraction options, and schedule morning appointments when you are less tired."
        ],
        "safety": [
            "Avoid using your teeth as tools to open packages, bite nails, or hold objects, as this can crack enamel or damage dental work.",
            "Seek prompt dental care if you experience warning signs of dental problems: persistent tooth pain, red/swollen/bleeding gums, or loose teeth."
        ]
    },
    "physical_activity": {
        "title": "Physical Activity Guidelines",
        "url": "https://medlineplus.gov/benefitsofexercise.html",
        "overview": "Physical activity guidelines recommend regular movement and exercise to optimize physical and mental health. Engaging in regular physical activity is one of the most effective actions you can take to prevent chronic diseases and improve longevity.",
        "recommendations": [
            "Aim for at least 150 minutes of moderate-intensity aerobic physical activity (such as brisk walking, swimming, or yard work) per week, or 75 minutes of vigorous exercise (such as running or aerobic dancing).",
            "Perform muscle-strengthening activities that involve all major muscle groups (legs, hips, back, abdomen, chest, shoulders, and arms) on 2 or more days a week.",
            "Incorporate balance and flexibility exercises (like stretching or yoga) to maintain range of motion and reduce injury risk.",
            "Limit sedentary behavior; stand up and move regularly throughout the day, especially if you have a desk job."
        ],
        "benefits": [
            "Strengthens the cardiovascular system and lowers resting blood pressure.",
            "Helps control weight by burning calories and maintaining muscle mass.",
            "Improves insulin sensitivity, reducing the risk of type 2 diabetes.",
            "Boosts mood, reduces symptoms of anxiety and depression, and improves sleep quality."
        ],
        "obstacles": [
            "**Lack of Time:** Feeling too busy to exercise. *How to overcome:* Schedule exercise like an appointment, break it into 10-minute blocks, or combine activity with other tasks (e.g., walking while taking phone calls or stretching while watching TV).",
            "**Low Motivation:** Feeling too tired or bored. *How to overcome:* Choose activities you genuinely enjoy, join a group fitness class, exercise with a friend, or listen to music/audiobooks during workouts."
        ],
        "safety": [
            "Listen to your body. Always warm up before exercising and cool down afterward.",
            "Stop exercising immediately and seek medical attention if you experience chest pain, shortness of breath, severe dizziness, or joint pain."
        ]
    },
    "pregnancy_care": {
        "title": "Pregnancy Care Guidelines",
        "url": "https://medlineplus.gov/prenatalcare.html",
        "overview": "Pregnancy care (prenatal care) guidelines provide health practices to support the mother's health and ensure the healthy growth and development of the fetus throughout pregnancy.",
        "recommendations": [
            "Schedule a prenatal checkup as soon as you suspect you are pregnant, and attend all follow-up appointments.",
            "Take a daily prenatal vitamin containing folic acid (at least 400 to 800 mcg) to help prevent neural tube defects.",
            "Eat a balanced diet rich in calcium, iron, protein, and fiber. Ensure all meats, eggs, and seafood are thoroughly cooked to prevent foodborne illness.",
            "Stay physically active with safe, low-impact exercises (such as walking, swimming, or prenatal yoga) unless advised otherwise by your doctor.",
            "Avoid alcohol, tobacco, recreational drugs, and limit daily caffeine intake to less than 200 mg.",
            "Consult your obstetrician before taking any prescription or over-the-counter medications, herbal supplements, or vitamins."
        ],
        "benefits": [
            "Lowers the risk of pregnancy complications, such as gestational diabetes, preeclampsia, or preterm birth.",
            "Supports healthy birth weight and organ development in the baby.",
            "Addresses maternal health issues (like anemia or high blood pressure) early.",
            "Prepares mothers physically and emotionally for labor and delivery."
        ],
        "obstacles": [
            "**Morning Sickness:** Nausea and vomiting making eating difficult. *How to overcome:* Eat small, frequent meals throughout the day, focus on dry carbohydrates (crackers, toast), sip ginger tea, and discuss options with your doctor if it becomes severe.",
            "**Fatigue:** Feeling exhausted, especially in the first and third trimesters. *How to overcome:* Prioritize rest, go to bed earlier, take short naps, and delegate chores."
        ],
        "safety": [
            "Seek immediate medical attention if you experience emergency warning signs: vaginal bleeding, leaking fluid, severe abdominal pain, sudden swelling of hands/face, persistent headache, visual disturbances, or a significant decrease in fetal movement."
        ]
    },
    "preventive_health_checkups": {
        "title": "Preventive Health Checkups",
        "url": "https://medlineplus.gov/healthcheckup.html",
        "overview": "Preventive health checkup guidelines recommend regular visits to healthcare professionals to monitor health status, receive vaccines, and screen for diseases before symptoms appear. Preventive care is essential for maintaining health and identifying issues early.",
        "recommendations": [
            "Schedule a comprehensive physical exam with a primary care doctor at least once a year.",
            "Monitor key health numbers regularly: blood pressure, cholesterol, blood glucose, and body mass index (BMI).",
            "Participate in age- and risk-appropriate cancer screenings, such as mammograms (breast cancer), colonoscopies (colorectal cancer), and Pap smears (cervical cancer).",
            "Keep immunization records up to date and receive annual vaccines (like the flu shot).",
            "Discuss lifestyle habits (diet, physical activity, alcohol/tobacco use) and mental health with your doctor."
        ],
        "benefits": [
            "Enables early detection of chronic conditions (like hypertension, high cholesterol, or cancer) when they are most treatable.",
            "Prevents vaccine-preventable illnesses and associated complications.",
            "Establishes a baseline of health and fosters a strong relationship with your primary care provider."
        ],
        "obstacles": [
            "**Cost and Insurance Barriers:** Avoiding checkups due to financial concerns. *How to overcome:* Many health insurance plans cover preventive checkups at no out-of-pocket cost. Community clinics and public health departments often offer free or sliding-scale screening services.",
            "**Fear of Diagnosis:** Avoiding doctor visits due to anxiety. *How to overcome:* Focus on the fact that identifying health issues early gives you the most control and options for treatment, preventing severe complications."
        ],
        "safety": [
            "Be prepared for your checkup: write down any symptoms (even minor ones), bring a list of all medications and supplements you take, and know your family medical history."
        ]
    },
    "screen_time_and_eye_health": {
        "title": "Screen Time and Eye Health Guidelines",
        "url": "https://medlineplus.gov/eyecare.html",
        "overview": "Screen time and eye health guidelines offer recommendations to minimize digital eye strain (computer vision syndrome) and protect vision health during prolonged screen use.",
        "recommendations": [
            "Follow the 20-20-20 rule: every 20 minutes, take a break to look at an object at least 20 feet away for at least 20 seconds.",
            "Position your screen 20 to 28 inches from your eyes. The top of the screen should be slightly below eye level so you look slightly downward.",
            "Adjust screen brightness to match the surrounding room lighting and reduce glare (use glare filters or adjust window blinds).",
            "Blink consciously and frequently to help keep the eyes moist.",
            "Take a 15-minute break away from screens for every 2 hours of continuous device use."
        ],
        "benefits": [
            "Prevents and reduces symptoms of digital eye strain, including dry eyes, burning, itching, or watery eyes.",
            "Reduces headaches, blurred vision, and double vision associated with screen use.",
            "Reduces neck, shoulder, and back pain by promoting better workstation ergonomics.",
            "Improves sleep quality by reducing blue light exposure before bedtime."
        ],
        "obstacles": [
            "**Work Demands:** Being unable to step away from the computer. *How to overcome:* Set an automated timer on your desktop, use phone notification reminders, and look out a window during phone calls.",
            "**Dry Eyes in Air-Conditioned Rooms:** Low humidity drying out eyes. *How to overcome:* Use a humidifier near your desk and use over-the-counter lubricating eye drops (artificial tears) if eye dryness persists."
        ],
        "safety": [
            "Schedule a comprehensive eye exam with an eye doctor at least every two years to check your prescription and screen for eye conditions.",
            "Consult an eye specialist immediately if you experience persistent eye pain, redness, or sudden changes in vision."
        ]
    },
    "sleep": {
        "title": "Sleep Guidelines",
        "url": "https://medlineplus.gov/sleepdisorders.html",
        "overview": "Sleep guidelines focus on sleep hygiene practices that promote consistent, high-quality, and restorative sleep. Getting enough sleep is a fundamental pillar of health, critical for physical recovery, cognitive function, and emotional balance.",
        "recommendations": [
            "Maintain a consistent sleep schedule: go to bed and wake up at the same time every day, including weekends.",
            "Create a sleep-conducive environment: keep your bedroom dark, quiet, relaxing, and cool (ideally around 60°F to 67°F or 15°C to 19°C).",
            "Remove electronic screens (smartphones, tablets, computers, and TVs) from the bedroom, and avoid screen use for at least 30-60 minutes before bed.",
            "Avoid large meals, caffeine, and alcohol close to bedtime, as they can disrupt sleep cycles.",
            "Engage in regular physical activity during the day, but avoid vigorous workouts close to bedtime.",
            "Establish a relaxing pre-sleep wind-down routine (such as reading, taking a warm bath, or listening to calming music)."
        ],
        "benefits": [
            "Improves memory, learning, concentration, and decision-making capabilities.",
            "Strengthens the immune system to help fight off infections.",
            "Regulates hormones that control appetite, reducing the risk of weight gain and obesity.",
            "Lowers the risk of chronic conditions, including heart disease, high blood pressure, and type 2 diabetes."
        ],
        "obstacles": [
            "**Racing Thoughts at Bedtime:** Feeling too stressed to sleep. *How to overcome:* Write a 'to-do' list or journal before bed to empty your mind, and practice relaxation exercises (like progressive muscle relaxation or box breathing) in bed.",
            "**Disruptive Sleep Environment:** Nighttime noise or light. *How to overcome:* Use earplugs, white noise machines, blackout curtains, or a comfortable eye mask."
        ],
        "safety": [
            "Avoid taking long afternoon naps, as they can interfere with your ability to fall asleep at night. Limit naps to 20-30 minutes.",
            "Consult a doctor if you experience chronic insomnia, loud snoring, choking/gasping during sleep, or persistent daytime fatigue."
        ]
    },
    "smoking_cessation": {
        "title": "Smoking Cessation Guidelines",
        "url": "https://medlineplus.gov/quittingsmoking.html",
        "overview": "Smoking cessation guidelines provide evidence-based methods and resources to help individuals quit tobacco use and overcome nicotine addiction. Quitting smoking is one of the most impactful choices you can make for your health, regardless of how long you have smoked.",
        "recommendations": [
            "Identify your personal smoking triggers (like stress, social gatherings, or coffee) and create a plan to avoid or manage them.",
            "Consider using FDA-approved nicotine replacement therapies (NRTs) such as nicotine patches, gums, or lozenges, or talk to a doctor about prescription non-nicotine medications.",
            "Seek behavioral counseling, join support groups, or utilize free resources like quitlines (call 1-800-QUIT-NOW in the U.S.).",
            "Practice the '4 D's' when a craving strikes:",
            "  - **Delay:** Wait 10 minutes; most cravings fade in this time.",
            "  - **Deep breathe:** Inhale and exhale slowly.",
            "  - **Drink water:** Sip water slowly.",
            "  - **Distract yourself:** Change your environment or start a task.",
            "Clean your home, car, and clothes to remove the smell of smoke, and throw away all ashtrays, lighters, and cigarettes."
        ],
        "benefits": [
            "Heart rate and blood pressure drop within 20 minutes of quitting.",
            "Lung function and circulation begin to improve within weeks.",
            "The risk of coronary heart disease is cut in half within 1 year of quitting, and stroke risk decreases significantly.",
            "Lowers the risk of lung cancer and other tobacco-related malignancies."
        ],
        "obstacles": [
            "**Nicotine Withdrawal Symptoms:** Experiencing irritability, anxiety, headaches, or weight gain. *How to overcome:* Use NRTs to ease physical cravings, drink water, snack on healthy foods (like celery or carrots), and exercise regularly to manage weight and stress.",
            "**Social Triggers:** Being around friends who smoke. *How to overcome:* Ask friends for support and request that they do not smoke around you, or choose smoke-free social environments."
        ],
        "safety": [
            "Consult a doctor before starting nicotine replacement therapies if you are pregnant, nursing, have cardiovascular disease, or take other regular medications."
        ]
    },
    "stress_management": {
        "title": "Stress Management Guidelines",
        "url": "https://medlineplus.gov/stress.html",
        "overview": "Stress management guidelines provide techniques to reduce physical and emotional tension. Learning to manage stress effectively is key to maintaining long-term physical health, mental focus, and emotional balance, preventing it from becoming chronic.",
        "recommendations": [
            "Incorporate regular physical exercise, which lowers stress hormones and triggers endorphins that improve mood.",
            "Practice relaxation techniques daily, such as deep diaphragmatic breathing, progressive muscle relaxation, or mindfulness meditation.",
            "Maintain a healthy diet and limit stimulants like caffeine, sugar, and alcohol, which can mimic or worsen the body's physical stress response.",
            "Learn to set boundaries, organize priorities, and say no to excessive personal or professional commitments.",
            "Stay connected with a supportive social network of friends, family, or support groups.",
            "Dedicate time to hobbies, creative outlets, or activities that bring you joy."
        ],
        "benefits": [
            "Lowers heart rate and blood pressure, reducing cardiovascular strain.",
            "Improves digestive health and reduces symptoms of irritable bowel syndrome (IBS).",
            "Strengthens the immune system, helping the body fight off illnesses.",
            "Improves sleep quality and daily focus."
        ],
        "obstacles": [
            "**Feeling Too Busy for Self-Care:** Not finding time to relax. *How to overcome:* Break stress relief into tiny, manageable segments—take 3 deep breaths before checking emails, or do a 5-minute stretch at your desk.",
            "**Unhealthy Coping Mechanisms:** Relying on smoking, drinking, or overeating to manage stress. *How to overcome:* Identify these behaviors and replace them with a healthy activity (e.g., going for a walk, calling a friend, or drinking herbal tea)."
        ],
        "safety": [
            "If stress feels unmanageable, leads to constant anxiety, or interferes with your ability to perform daily functions, consult a healthcare provider or mental health professional."
        ]
    },
    "vaccination": {
        "title": "Vaccination Guidelines",
        "url": "https://medlineplus.gov/vaccines.html",
        "overview": "Vaccination guidelines detail the recommended immunization schedules to protect individuals and populations from infectious diseases. Vaccines stimulate the immune system to build active immunity without causing the illness itself, preventing outbreaks and complications.",
        "recommendations": [
            "Follow the recommended childhood immunization schedule to protect infants and children early in life from severe diseases.",
            "Stay up to date on adult vaccines, including:",
            "  - The annual influenza (flu) vaccine.",
            "  - Tetanus, diphtheria, and pertussis (Tdap) booster every 10 years.",
            "  - Pneumococcal and shingles vaccines for older adults (typically starting at age 50 or 65 depending on the vaccine).",
            "  - Recommended COVID-19 vaccines and boosters.",
            "Check and receive required immunizations before traveling internationally.",
            "Maintain an immunization record and share it with your healthcare providers."
        ],
        "benefits": [
            "Confers individual protection, preventing infection or reducing disease severity.",
            "Establishes herd immunity, which protects individuals who cannot receive vaccines (e.g., infants, people with severe allergies or compromised immune systems).",
            "Reduces hospitalization rates and healthcare costs associated with infectious disease outbreaks.",
            "Eradicates or controls severe diseases globally (such as polio, measles, and smallpox)."
        ],
        "obstacles": [
            "**Fear of Side Effects or Needle Anxiety:** Avoiding vaccines due to discomfort or concern. *How to overcome:* Understand that most side effects are mild and transient. Let the provider know if you are anxious; practice deep breathing during the injection, and keep the arm moving afterward to reduce soreness.",
            "**Vaccine Hesitancy:** Being influenced by misinformation. *How to overcome:* Rely on peer-reviewed, evidence-based scientific research from public health agencies (CDC, WHO, FDA) and consult a primary care doctor."
        ],
        "safety": [
            "Common, mild vaccine side effects include soreness/redness at the injection site, low-grade fever, or mild fatigue, which resolve in 1-2 days.",
            "Inform your healthcare provider if you have a history of severe allergic reactions (anaphylaxis) or if you are immunocompromised before receiving live vaccines."
        ]
    },
    "weight_management": {
        "title": "Weight Management Guidelines",
        "url": "https://medlineplus.gov/weightcontrol.html",
        "overview": "Weight management guidelines outline evidence-based practices for achieving and maintaining a healthy body weight. Long-term weight management is built on sustainable lifestyle changes rather than restrictive short-term dieting.",
        "recommendations": [
            "Adopt a healthy, balanced eating pattern that focuses on whole foods, vegetables, fruits, lean proteins, and whole grains, while limiting processed foods and added sugars.",
            "Engage in regular physical activity, aiming for 150 to 300 minutes of moderate-intensity exercise per week to assist in weight maintenance.",
            "Monitor portion sizes and practice mindful eating, eating slowly and stopping when you are comfortably satisfied.",
            "Set realistic, gradual weight loss goals (such as losing 1 to 2 pounds per week), which are more sustainable over time.",
            "Prioritize stress management and adequate sleep (7-9 hours), as sleep deprivation and chronic stress elevate cortisol, which increases appetite and fat storage.",
            "Track progress, such as keeping a food journal or weighing yourself weekly under consistent conditions."
        ],
        "benefits": [
            "Lowers the risk of type 2 diabetes, heart disease, high blood pressure, and stroke.",
            "Reduces joint pain and stress on the knees, hips, and lower back, improving mobility.",
            "Improves respiratory function and lowers the risk of sleep apnea.",
            "Boosts energy levels, self-esteem, and overall physical vitality."
        ],
        "obstacles": [
            "**Fad Diets:** Trying restrictive 'crash' diets that are impossible to maintain. *How to overcome:* Shift focus from restriction to adding healthy habits (e.g., adding a serving of vegetables to meals), and prioritize foods you enjoy.",
            "**Emotional Eating:** Eating in response to stress, boredom, or sadness. *How to overcome:* Learn to distinguish physical hunger from emotional hunger. Practice alternative actions when emotional cues arise, such as journaling, calling a friend, or taking a walk."
        ],
        "safety": [
            "Consult a healthcare professional before initiating a weight management plan, especially if you have cardiovascular conditions, metabolic disorders, or plan to use weight loss medications.",
            "Avoid weight loss supplements or over-the-counter diet pills that promise fast results, as they are often unregulated and can be dangerous."
        ]
    }
}

DATA_DIR = "data/guidelines"

def main():
    print("Starting guidelines data update script...")
    os.makedirs(DATA_DIR, exist_ok=True)
    
    for filename, data in GUIDELINES_DATA.items():
        filepath = os.path.join(DATA_DIR, f"{filename}.md")
        
        # Build Markdown content
        content = f"# {data['title']}\n\n"
        content += f"**Source:** [MedlinePlus]({data['url']})\n\n"
        content += f"## Overview\n{data['overview']}\n\n"
        
        content += "## Key Recommendations\n"
        for rec in data['recommendations']:
            content += f"- {rec}\n"
        content += "\n"
        
        content += "## Health Benefits\n"
        for benefit in data['benefits']:
            content += f"- {benefit}\n"
        content += "\n"
        
        content += "## Common Obstacles and How to Overcome Them\n"
        for obs in data['obstacles']:
            content += f"- {obs}\n"
        content += "\n"
        
        content += "## Additional Safety and Precautions\n"
        for safe in data['safety']:
            content += f"- {safe}\n"
        
        # Write to file
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        
        print(f"Updated: {filepath}")
        
    print("Finished updating all guidelines files.")

if __name__ == "__main__":
    main()
