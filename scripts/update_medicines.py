import os

MEDICINES_DATA = {
    "acetaminophen": {
        "title": "Acetaminophen",
        "url": "https://medlineplus.gov/painrelievers.html",
        "overview": "Acetaminophen (also known internationally as paracetamol) is a widely used over-the-counter analgesic (pain reliever) and antipyretic (fever reducer). It works primarily in the central nervous system to block pain signals and reduce fever. Unlike nonsteroidal anti-inflammatory drugs (NSAIDs), acetaminophen does not reduce inflammation, swelling, or joint irritation.",
        "uses": [
            "Relief of mild to moderate pain (such as headaches, muscle aches, toothaches, backaches, and arthritis pain)",
            "Reduction of fever associated with common colds, flu, and other viral or bacterial infections",
            "Pain management in patients who cannot tolerate NSAIDs due to stomach ulcers or kidney issues"
        ],
        "side_effects": [
            "Generally safe when taken at recommended dosages",
            "Rare side effects include skin rash or mild allergic reactions",
            "Signs of severe allergic reaction (hives, swelling of face/lips/throat, difficulty breathing)",
            "Serious side effects indicating liver toxicity (nausea, upper abdominal pain, dark urine, clay-colored stools, yellowing of skin or eyes)"
        ],
        "precautions": [
            "**Critical Liver Warning:** Taking too much acetaminophen can cause severe, irreversible liver damage or acute liver failure. Do not exceed the maximum daily limit of 4,000 mg for adults (some medical professionals recommend a lower limit of 3,000 mg/day, especially for elderly or regular users).",
            "Avoid consuming alcohol while taking acetaminophen, as this significantly increases the risk of liver damage.",
            "Check the labels of all other medications you are taking, particularly over-the-counter cold, flu, sinus, and sleep remedies, as many also contain acetaminophen. Taking multiple products with acetaminophen can result in an accidental overdose.",
            "Consult a doctor before taking acetaminophen if you have active liver disease, a history of alcohol abuse, or severe kidney impairment."
        ]
    },
    "amoxicillin": {
        "title": "Amoxicillin",
        "url": "https://medlineplus.gov/druginfo/meds/a685001.html",
        "overview": "Amoxicillin is a moderate-spectrum, penicillin-type antibiotic. It is a prescription-only medication that treats bacterial infections by stopping the growth of bacteria. Amoxicillin is completely ineffective against viral infections, such as the common cold, influenza, or infectious mononucleosis.",
        "uses": [
            "Treatment of bacterial infections of the middle ear (otitis media), throat (strep throat, tonsillitis), and sinuses (sinusitis)",
            "Treatment of lower respiratory tract bacterial infections, such as bronchitis and pneumonia",
            "Treatment of bacterial infections of the skin and urinary tract (UTIs)",
            "Dual-therapy usage for H. pylori infections of the stomach (often combined with other medications)"
        ],
        "side_effects": [
            "Common side effects include mild nausea, vomiting, diarrhea, headache, or temporary changes in taste",
            "Severe, persistent, watery or bloody diarrhea accompanied by stomach cramps (signs of Clostridioides difficile-associated diarrhea, which can occur up to months after stopping treatment)",
            "Allergic reactions, ranging from mild skin rashes to life-threatening anaphylaxis (hives, facial swelling, wheezing, or difficulty breathing)"
        ],
        "precautions": [
            "Do not take amoxicillin if you have a known history of allergy to penicillin, ampicillin, or cephalosporin antibiotics.",
            "**Critical Compliance Warning:** Always complete the full course of amoxicillin as prescribed by your doctor, even if you feel completely better after a few days. Stopping the antibiotic early can allow surviving bacteria to multiply, leading to a recurrence of the infection and the development of antibiotic-resistant bacteria.",
            "Amoxicillin can cause a non-allergic, widespread skin rash in patients who have infectious mononucleosis (mono). Do not take amoxicillin if mono is suspected.",
            "Inform your doctor if you have kidney disease, asthma, or a history of drug allergies before starting treatment."
        ]
    },
    "antacids": {
        "title": "Antacids",
        "url": "https://medlineplus.gov/gerd.html",
        "overview": "Antacids are over-the-counter medications designed to quickly neutralize the hydrochloric acid secreted by the stomach. They typically contain active mineral salts such as calcium carbonate, magnesium hydroxide, aluminum hydroxide, or sodium bicarbonate. They provide rapid, temporary relief from acid-related discomfort but do not treat the underlying causes of acid production.",
        "uses": [
            "Rapid relief of temporary heartburn, acid indigestion, and sour stomach",
            "Management of mild symptoms of gastroesophageal reflux disease (GERD)",
            "Relief of stomach discomfort associated with gastritis or peptic ulcer disease"
        ],
        "side_effects": [
            "Common side effects vary by active ingredient:",
            "- Calcium carbonate and aluminum hydroxide antacids frequently cause constipation.",
            "- Magnesium hydroxide antacids frequently act as a laxative and cause diarrhea.",
            "Sodium bicarbonate antacids can cause gas, bloating, and fluid retention.",
            "Rebound acidity (increased stomach acid production) after the effect wears off, especially with calcium carbonate."
        ],
        "precautions": [
            "Antacids can significantly affect the absorption of other medications in the digestive tract. Do not take antacids within 2 hours of taking other prescription medicines (especially antibiotics like tetracyclines or fluoroquinolones, or iron supplements).",
            "Do not use antacids for more than 2 consecutive weeks without consulting a doctor. Persistent heartburn can be a symptom of a more serious condition, such as GERD, peptic ulcers, or esophageal damage.",
            "Patients with kidney disease must consult a doctor before taking magnesium- or aluminum-containing antacids, as their kidneys may not be able to filter out these minerals, leading to toxic buildup.",
            "If you are on a low-sodium diet, check labels carefully, as some antacids (especially effervescent ones) contain high levels of sodium."
        ]
    },
    "aspirin": {
        "title": "Aspirin",
        "url": "https://medlineplus.gov/bloodthinners.html",
        "overview": "Aspirin (acetylsalicylic acid) is a nonsteroidal anti-inflammatory drug (NSAID) and a potent antiplatelet agent (often referred to as a blood thinner). It works by blocking certain natural enzymes in the body to reduce pain, fever, and inflammation, and by preventing platelets in the blood from sticking together to form clots.",
        "uses": [
            "Relief of mild to moderate pain (such as headaches, muscle pain, and joint pain) and reduction of fever",
            "Reduction of inflammation and swelling associated with inflammatory conditions like rheumatoid arthritis",
            "Low-dose prevention (typically 81 mg daily) of heart attacks, ischemic strokes, and blood clot formation in individuals at high risk, under strict medical supervision"
        ],
        "side_effects": [
            "Common side effects include mild stomach upset, indigestion, heartburn, and increased bruising or minor bleeding",
            "Gastrointestinal ulcers, irritation, or bleeding (indicated by vomiting blood, coffee-ground-like vomit, or black, tarry stools)",
            "Ringing in the ears (tinnitus) or hearing loss, which are signs of aspirin toxicity",
            "Allergic reactions, including hives, asthma attacks, or swelling of the face and throat"
        ],
        "precautions": [
            "**Critical Pediatric Warning:** Never give aspirin to children or teenagers recovering from viral infections (especially chickenpox or influenza) due to the risk of Reye's syndrome. Reye's syndrome is a rare but extremely serious, potentially fatal condition that causes swelling in the brain and liver.",
            "Because aspirin thins the blood, it increases the risk of bleeding. Consult a doctor before taking aspirin if you have a history of stomach ulcers, bleeding disorders (like hemophilia), asthma, nasal polyps, or if you are taking other anticoagulants (blood thinners) or NSAIDs.",
            "Avoid taking aspirin regularly in late pregnancy (third trimester) as it can cause complications for both mother and fetus.",
            "Stop taking aspirin before scheduled surgeries or dental procedures as directed by your surgeon/dentist."
        ]
    },
    "calcium_supplements": {
        "title": "Calcium Supplements",
        "url": "https://medlineplus.gov/calcium.html",
        "overview": "Calcium supplements are dietary supplements used to ensure sufficient levels of calcium, a mineral that is critical for developing and maintaining strong bones, muscle function, nerve transmission, and blood clotting. The most common forms are calcium carbonate (which requires stomach acid for absorption and should be taken with food) and calcium citrate (which is absorbed well with or without food).",
        "uses": [
            "Prevention and treatment of calcium deficiency (hypocalcemia)",
            "Support for bone health and prevention of bone loss in conditions like osteoporosis or osteopenia",
            "Supplementation for individuals who cannot meet daily calcium requirements through diet alone (e.g., lactose intolerance, vegan diets)"
        ],
        "side_effects": [
            "Common side effects include gas, bloating, and constipation (more common with calcium carbonate)",
            "Extremely high doses can cause hypercalcemia (excess calcium in the blood), characterized by nausea, vomiting, confusion, severe weakness, and kidney problems"
        ],
        "precautions": [
            "Excessive calcium supplementation increases the risk of developing kidney stones. Do not exceed the recommended daily upper limit of calcium (typically 2,000 mg to 2,500 mg per day from both diet and supplements combined).",
            "Calcium supplements can interfere with the absorption of several medications, including thyroid hormone replacement drugs (levothyroxine), bisphosphonates, and certain antibiotics. Take calcium supplements at least 2 to 4 hours apart from these medications.",
            "For optimal absorption, do not take more than 500 mg to 600 mg of elemental calcium in a single dose. The body cannot absorb larger amounts efficiently at one time.",
            "Ensure adequate Vitamin D intake, as it is essential for the body to absorb calcium effectively."
        ]
    },
    "diclofenac": {
        "title": "Diclofenac",
        "url": "https://medlineplus.gov/druginfo/meds/a689002.html",
        "overview": "Diclofenac is a potent prescription nonsteroidal anti-inflammatory drug (NSAID). It works by blocking the COX enzymes, which reduces the production of prostaglandins that cause pain, swelling, and inflammation in the body. It is available as oral tablets, capsules, topical gels (commonly used for joints), and patches.",
        "uses": [
            "Relief of pain, joint stiffness, and swelling associated with osteoarthritis, rheumatoid arthritis, and ankylosing spondylitis",
            "Management of acute musculoskeletal pain, sports injuries, and menstrual cramps (dysmenorrhea)",
            "Topical relief of joint pain in superficial joints, such as the knees, hands, or wrists"
        ],
        "side_effects": [
            "Common side effects include heartburn, stomach pain, nausea, indigestion, diarrhea, constipation, headache, and dizziness",
            "Topical gel usage can cause localized skin dryness, itching, or redness at the application site",
            "Gastrointestinal bleeding or ulcers (vomiting blood or passing black, tarry stools)",
            "Kidney damage (fluid retention, swelling in legs/feet, decreased urination)",
            "Liver irritation (indicated by abnormal liver function tests, jaundice, fatigue)"
        ],
        "precautions": [
            "**NSAID Warning:** Diclofenac can significantly increase the risk of serious cardiovascular events (like heart attacks or strokes), which can be fatal. This risk increases with duration of use and in patients with pre-existing heart disease or cardiovascular risk factors.",
            "Diclofenac also increases the risk of severe gastrointestinal bleeding, ulceration, and perforation of the stomach or intestines. It should be used with extreme caution in patients with a history of ulcers or stomach bleeding.",
            "Do not use diclofenac immediately before or after heart coronary artery bypass graft (CABG) surgery.",
            "Avoid taking diclofenac concurrently with other oral NSAIDs (like ibuprofen or naproxen) or aspirin, as this increases the risk of severe side effects."
        ]
    },
    "ibuprofen": {
        "title": "Ibuprofen",
        "url": "https://medlineplus.gov/painrelievers.html",
        "overview": "Ibuprofen is a widely used over-the-counter nonsteroidal anti-inflammatory drug (NSAID). It works by inhibiting the enzymes (COX-1 and COX-2) that produce prostaglandins, which are chemicals in the body that trigger pain, inflammation, and fever.",
        "uses": [
            "Relief of mild to moderate pain (such as dental pain, headaches, muscle strains, menstrual cramps, backaches, and minor arthritis)",
            "Reduction of fever associated with common respiratory infections, flu, or other ailments",
            "Reduction of inflammatory swelling and soreness from minor injuries or joint disorders"
        ],
        "side_effects": [
            "Common side effects include nausea, stomach upset, mild heartburn, dizziness, headache, or ringing in the ears",
            "Severe stomach bleeding, ulcers, or intestinal holes (marked by abdominal pain, vomiting blood, or black, tarry stools)",
            "Fluid retention, swelling in ankles or feet, and elevated blood pressure",
            "Kidney impairment or failure (especially in dehydrated individuals or those with pre-existing kidney disease)"
        ],
        "precautions": [
            "**NSAID Warning:** Ibuprofen can increase the risk of serious cardiovascular events (heart attack, stroke), particularly at high doses or with long-term use. Do not take ibuprofen if you have active heart disease or have recently had heart surgery.",
            "Avoid taking ibuprofen if you have a history of stomach ulcers, gastrointestinal bleeding, or severe kidney or liver disease.",
            "Take ibuprofen with food, milk, or an antacid to minimize stomach upset and irritation.",
            "Do not take ibuprofen during the last three months of pregnancy (third trimester) unless directed by a doctor, as it can cause heart defects in the fetus and complications during delivery.",
            "Avoid taking multiple NSAIDs concurrently."
        ]
    },
    "insulin": {
        "title": "Insulin",
        "url": "https://medlineplus.gov/diabetesmedicines.html",
        "overview": "Insulin is a vital pancreatic hormone that allows the cells in the body to absorb glucose (sugar) from the bloodstream and use it for energy. For individuals with diabetes, prescription injectable insulin serves as a replacement or supplement for the body's natural insulin. It is administered via subcutaneous injections (under the skin) or insulin pumps.",
        "uses": [
            "Essential, life-long management of blood glucose levels in all patients with Type 1 diabetes (where the pancreas produces no insulin)",
            "Management of blood glucose levels in patients with Type 2 diabetes when oral medications and lifestyle changes are insufficient",
            "Control of blood glucose in gestational diabetes during pregnancy to protect both mother and baby"
        ],
        "side_effects": [
            "**Hypoglycemia (low blood sugar)** is the most common and critical side effect, caused by taking too much insulin, skipping meals, or exercising excessively",
            "Symptoms of hypoglycemia include shaking, sweating, rapid heartbeat, dizziness, confusion, irritability, hunger, and if untreated, loss of consciousness or seizures",
            "Localized reactions at the injection site (redness, swelling, itching, or pain)",
            "Lipodystrophy (changes in skin texture or fat distribution at injection sites due to repeated injections in the same spot)"
        ],
        "precautions": [
            "**Hypoglycemia Management:** Always carry a fast-acting source of sugar (such as glucose tablets, fruit juice, non-diet soda, or hard candy) to immediately treat symptoms of low blood sugar.",
            "Dosage and timing of insulin must be carefully coordinated with carbohydrate intake, meals, and physical exercise. Changes in routine can lead to dangerous blood sugar swings.",
            "**Injection Site Rotation:** Rotate injection sites daily (e.g., abdomen, thighs, outer arms) to prevent fat accumulation or tissue damage (lipodystrophy), which can alter insulin absorption.",
            "Never share insulin pens, syringes, or cartridges with another person, even if the needle is changed, due to the risk of spreading blood-borne pathogens.",
            "Regularly monitor blood glucose levels using a glucometer or continuous glucose monitor (CGM) as directed by your healthcare team."
        ]
    },
    "iron_supplements": {
        "title": "Iron Supplements",
        "url": "https://medlineplus.gov/iron.html",
        "overview": "Iron supplements are mineral supplements containing elemental iron (commonly in the form of ferrous sulfate, ferrous gluconate, or ferrous fumarate). Iron is a critical component of hemoglobin, the protein in red blood cells that carries oxygen from the lungs throughout the body. Iron supplements are used to restore depleted iron reserves in the body.",
        "uses": [
            "Treatment and prevention of iron-deficiency anemia (characterized by low red blood cells, fatigue, and pale skin)",
            "Iron supplementation during pregnancy to support fetal development and increased maternal blood volume",
            "Dietary supplementation for individuals with poor iron absorption or chronic blood loss"
        ],
        "side_effects": [
            "Common gastrointestinal side effects include constipation, abdominal cramping, nausea, vomiting, or diarrhea",
            "Dark green or black-colored stools (this is a harmless, expected side effect of unabsorbed iron)",
            "Temporary staining of the teeth (with liquid iron formulations)"
        ],
        "precautions": [
            "**Critical Pediatric Poisoning Warning:** Iron overdose is a leading cause of accidental poisoning deaths in children under 6 years old. Keep iron supplements strictly out of the reach of children in child-resistant packaging. In case of accidental overdose, seek emergency medical care immediately.",
            "Iron supplements are best absorbed when taken on an empty stomach (typically 1 hour before or 2 hours after meals). However, if severe stomach irritation or nausea occurs, they may be taken with a small amount of food.",
            "Avoid taking iron supplements at the same time as antacids, dairy products, eggs, tea, coffee, or calcium supplements, as these substances significantly decrease iron absorption. Space them at least 2 hours apart.",
            "Taking iron supplements with Vitamin C (or a glass of orange juice) can help enhance iron absorption in the stomach."
        ]
    },
    "metformin": {
        "title": "Metformin",
        "url": "https://medlineplus.gov/druginfo/meds/a696005.html",
        "overview": "Metformin is a prescription-only oral medication belonging to the biguanide class of antidiabetics. It is the first-line medication recommended for the management of Type 2 diabetes. Metformin works by lowering glucose production in the liver, increasing insulin sensitivity in muscle tissue, and delaying glucose absorption in the intestines. It does not cause the pancreas to produce more insulin, making the risk of hypoglycemia very low when used alone.",
        "uses": [
            "Management of blood glucose levels in adults and children (10 years and older) with Type 2 diabetes, combined with diet and exercise",
            "Off-label treatment for Polycystic Ovary Syndrome (PCOS) to help regulate menstrual cycles and improve insulin resistance",
            "Prevention or delay of Type 2 diabetes in high-risk individuals with prediabetes"
        ],
        "side_effects": [
            "Common gastrointestinal side effects include nausea, vomiting, diarrhea, abdominal gas, bloating, and metallic taste in the mouth (these usually resolve within a few weeks)",
            "Decreased absorption of Vitamin B12 over long-term use",
            "Serious side effects including lactic acidosis (rare but life-threatening accumulation of lactic acid in the blood)"
        ],
        "precautions": [
            "**Lactic Acidosis Alert:** Lactic acidosis is a medical emergency characterized by deep/rapid breathing, severe muscle pain, extreme fatigue, drowsiness, and abdominal discomfort. The risk is elevated in patients with severe kidney disease, liver failure, congestive heart failure, or severe dehydration.",
            "Metformin is strictly contraindicated in patients with severe renal (kidney) impairment (estimated glomerular filtration rate / eGFR below 30 mL/min). Kidney function must be evaluated before starting and monitored regularly.",
            "Avoid excessive alcohol consumption while taking metformin, as alcohol increases the risk of lactic acidosis.",
            "Metformin may need to be temporarily discontinued before surgical procedures or imaging tests that use contrast dyes containing iodine, as these can affect kidney function."
        ]
    },
    "naproxen": {
        "title": "Naproxen",
        "url": "https://medlineplus.gov/painrelievers.html",
        "overview": "Naproxen is an over-the-counter and prescription nonsteroidal anti-inflammatory drug (NSAID). Like other NSAIDs, it inhibits prostaglandin synthesis to reduce pain, fever, and swelling. However, naproxen is longer-acting than ibuprofen, providing relief that typically lasts up to 12 hours, allowing for twice-daily dosing.",
        "uses": [
            "Relief of mild to moderate pain (such as headaches, muscle strains, dental pain, backaches, and menstrual cramps)",
            "Reduction of pain, stiffness, and inflammation associated with osteoarthritis, rheumatoid arthritis, ankylosing spondylitis, and acute gout attacks",
            "Reduction of fever"
        ],
        "side_effects": [
            "Common side effects include indigestion, heartburn, nausea, stomach discomfort, headache, dizziness, or drowsiness",
            "Increased risk of stomach bleeding and ulcers (vomiting blood, or passing dark, tarry stools)",
            "Kidney damage or fluid retention (swelling in the lower limbs)",
            "Elevated blood pressure and potential liver function changes"
        ],
        "precautions": [
            "**NSAID Warning:** Naproxen can increase the risk of serious cardiovascular events, including heart attack or stroke, which can occur without warning. Avoid naproxen if you have severe heart failure or have recently had heart surgery.",
            "Naproxen also increases the risk of severe, bleeding gastrointestinal ulcers. Avoid use if you have a history of stomach ulcers, bleeding disorders, or are taking other NSAIDs or oral blood thinners.",
            "Do not take naproxen in late pregnancy (third trimester) as it can cause premature closure of the fetal ductus arteriosus and kidney dysfunction in the fetus.",
            "Take naproxen with a full glass of water, and with food or milk if stomach upset occurs."
        ]
    },
    "ors_(oral_rehydration_salts)": {
        "title": "Oral Rehydration Salts (ORS)",
        "url": "https://medlineplus.gov/dehydration.html",
        "overview": "Oral Rehydration Salts (ORS) are dry packets containing a scientifically balanced mixture of glucose (sugar) and essential salts (sodium chloride, potassium chloride, and trisodium citrate). When dissolved in clean drinking water, this solution utilizes the sodium-glucose cotransport mechanism in the small intestine to maximize water and electrolyte absorption, rapidly reversing dehydration.",
        "uses": [
            "Prevention and treatment of mild to moderate dehydration caused by acute diarrhea, vomiting, or gastroenteritis",
            "Rehydration and electrolyte replenishment following excessive sweating due to high heat exposure or intense physical exertion"
        ],
        "side_effects": [
            "Extremely safe with virtually no side effects when prepared and administered correctly",
            "Vomiting can occur if the solution is consumed too quickly (drinking in small, frequent sips resolves this)",
            "Improper dilution (using too little water) can cause high sodium levels (hypernatremia), resulting in irritability, muscle twitching, or seizures"
        ],
        "precautions": [
            "**Strict Reconstitution Guidelines:** Always dissolve the ORS packet in the exact volume of clean, safe drinking water specified on the packaging instructions (typically 1 liter or 200 mL depending on packet size). Do not use boiling water to mix (though you can use cooled boiled water), and do not boil the solution after mixing.",
            "Never dissolve ORS in liquids other than water (such as milk, fruit juice, soft drinks, or soup), as this alters the osmolarity and can worsen diarrhea and dehydration.",
            "Keep the prepared ORS solution covered and refrigerated. Discard any unused solution after 24 hours (or 1 hour if kept at room temperature) to prevent bacterial growth.",
            "ORS does not stop diarrhea itself, but it prevents the dangerous dehydration associated with it. Seek emergency medical care if the patient shows signs of severe dehydration, such as lethargy, sunken eyes, inability to drink, or absence of urination."
        ]
    },
    "paracetamol": {
        "title": "Paracetamol",
        "url": "https://medlineplus.gov/painrelievers.html",
        "overview": "Paracetamol is the international nonproprietary name (INN) for the active ingredient known in the United States as Acetaminophen. It is a widely used over-the-counter pain reliever (analgesic) and fever reducer (antipyretic). Paracetamol does not belong to the NSAID class, meaning it has no significant anti-inflammatory properties.",
        "uses": [
            "Temporary relief of mild to moderate pain (such as headaches, migraines, muscle aches, backaches, toothaches, and menstrual cramps)",
            "Reduction of fever associated with common colds, flu, and viral infections",
            "Alternative pain management for patients who cannot take NSAIDs due to stomach sensitivity, ulcers, or anticoagulant therapy"
        ],
        "side_effects": [
            "Highly safe when taken at recommended dosages",
            "Rare side effects include mild skin rash or itching",
            "Serious side effects including acute liver damage if taken in excessive amounts or combined with alcohol"
        ],
        "precautions": [
            "**Critical Toxicity Warning:** Paracetamol overdose can cause severe, life-threatening liver failure. Do not exceed the maximum recommended daily dose of 4,000 mg for adults (typically 8 tablets of 500 mg each).",
            "Ensure you do not take other medications containing paracetamol or acetaminophen concurrently. Paracetamol is a common ingredient in over-the-counter remedies for coughs, colds, and sinus pain.",
            "Avoid regular alcohol consumption while taking paracetamol, as it increases the risk of hepatotoxicity (liver damage).",
            "Consult a doctor before use if you have chronic liver disease, severe kidney disease, or are malnourished."
        ]
    },
    "vitamin_d": {
        "title": "Vitamin D",
        "url": "https://medlineplus.gov/vitamind.html",
        "overview": "Vitamin D is a essential fat-soluble vitamin that plays a vital role in calcium and phosphorus absorption, which are necessary for building and maintaining strong, healthy bones. It also supports immune function, muscle health, and cell growth. The two main forms found in supplements are Vitamin D3 (cholecalciferol, the natural form produced by the skin in response to sunlight) and Vitamin D2 (ergocalciferol).",
        "uses": [
            "Prevention and treatment of vitamin D deficiency",
            "Prevention of bone disorders such as rickets in children and osteomalacia (softening of bones) in adults",
            "Co-therapy in the prevention and management of osteoporosis, combined with calcium supplements",
            "Support for general immune health and muscle function"
        ],
        "side_effects": [
            "No side effects when taken at recommended dietary levels",
            "Extremely high doses over long periods can cause vitamin D toxicity (hypervitaminosis D), leading to hypercalcemia (excess calcium in the blood)",
            "Symptoms of hypercalcemia include nausea, vomiting, poor appetite, constipation, excessive thirst, frequent urination, confusion, kidney stones, and muscle weakness"
        ],
        "precautions": [
            "Avoid taking extremely high daily doses of Vitamin D (above the recommended dietary allowance or the upper daily limit of 4,000 IU, unless prescribed and monitored by a doctor) to prevent toxicity.",
            "Because Vitamin D is fat-soluble, excess amounts accumulate in body fat and the liver rather than being excreted in urine, which can lead to long-term toxicity if over-supplemented.",
            "Consult a doctor if you have kidney disease, sarcoidosis, or high calcium levels in your blood before taking Vitamin D supplements.",
            "Vitamin D supplements are fat-soluble and are best absorbed when taken with a meal that contains healthy fats."
        ]
    }
}

DATA_DIR = "data/medicines"

def main():
    print("Starting medicine data update script...")
    os.makedirs(DATA_DIR, exist_ok=True)
    
    for filename, data in MEDICINES_DATA.items():
        filepath = os.path.join(DATA_DIR, f"{filename}.md")
        
        # Build Markdown content
        content = f"# {data['title']}\n\n"
        content += f"**Source:** [MedlinePlus]({data['url']})\n\n"
        content += f"## Overview\n{data['overview']}\n\n"
        
        content += "## Uses\n"
        for use in data['uses']:
            content += f"- {use}\n"
        content += "\n"
        
        content += "## Side Effects\n"
        for side_effect in data['side_effects']:
            content += f"- {side_effect}\n"
        content += "\n"
        
        content += "## Precautions and Warnings\n"
        for precaution in data['precautions']:
            content += f"- {precaution}\n"
        
        # Write to file
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        
        print(f"Updated: {filepath}")
        
    print("Finished updating all medicine files.")

if __name__ == "__main__":
    main()
