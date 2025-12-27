# app/db/seed_llm_training_questions.py
import asyncio
from mongo import db

# ----------------------------------------------------
# PASTE YOUR FULL 100-PROMPT DATASET HERE
# ----------------------------------------------------
LLM_TRAINING_DATA = [

    # -----------------------------
    # CATEGORY 1 — DOSHA IDENTIFICATION (1–10)
    # -----------------------------

    {
        "question": "I feel cold most of the day and my hands and feet are always chilly. What does this indicate?",
        "tags": ["vata", "temperature", "dosha_identification"],
        "expected_output": "This is commonly linked to a Vata imbalance, which creates coldness and dryness. Warm foods, oil massage, and grounding routines help."
    },
    {
        "question": "My appetite changes every single day. Some days I skip meals, other days I’m very hungry. Is this normal?",
        "tags": ["vata", "appetite", "digestion"],
        "expected_output": "An irregular appetite usually indicates Vata imbalance. Try warm, cooked meals at consistent times to stabilize digestion."
    },
    {
        "question": "I get irritated and angry very quickly. Is this related to Pitta?",
        "tags": ["pitta", "emotions", "heat"],
        "expected_output": "Yes, sharp irritation and heat are classic signs of elevated Pitta. Cooling foods and calming breathing exercises help."
    },
    {
        "question": "I gain weight easily even when I don’t eat much. Why is this happening?",
        "tags": ["kapha", "weight", "metabolism"],
        "expected_output": "This often indicates Kapha imbalance. Slow metabolism, heaviness, and water retention are common signs."
    },
    {
        "question": "My skin is extremely dry and cracks easily. Which dosha is responsible?",
        "tags": ["vata", "skin", "dryness"],
        "expected_output": "Dry cracking skin is a Vata symptom. Warm oil massage and including healthy fats can help."
    },
    {
        "question": "I feel heat in my stomach and chest after eating. What does that mean?",
        "tags": ["pitta", "digestion", "acidity"],
        "expected_output": "This suggests Pitta imbalance causing acidity. Cooling foods like cucumber and coconut water help reduce heat."
    },
    {
        "question": "I oversleep and still feel tired. Why?",
        "tags": ["kapha", "sleep", "fatigue"],
        "expected_output": "Oversleeping and heaviness are Kapha signs. Stimulating morning yoga and light foods help energize you."
    },
    {
        "question": "I overthink constantly. What should I do?",
        "tags": ["vata", "mind", "stress"],
        "expected_output": "Overthinking comes from Vata imbalance. Grounding foods and calming breathing techniques help settle the mind."
    },
    {
        "question": "I have frequent acne and feel heat in my body. Is it Pitta?",
        "tags": ["pitta", "skin", "heat"],
        "expected_output": "Yes, inflammatory acne and excess heat reflect high Pitta. Cooling herbs and foods can help balance it."
    },
    {
        "question": "My digestion is always slow. Why?",
        "tags": ["kapha", "digestion"],
        "expected_output": "Slow digestion is a Kapha sign. Warm, spiced meals can help improve metabolism."
    },

    # -----------------------------
    # CATEGORY 2 — AYURVEDA REMEDIES (11–20)
    # -----------------------------

    {
        "question": "What are the best remedies to balance Vata at home?",
        "tags": ["vata", "remedies"],
        "expected_output": "Warm oil massage, ginger tea, grounding foods, and steady routines help balance Vata."
    },
    {
        "question": "How do I reduce acidity naturally using Ayurveda?",
        "tags": ["pitta", "acidity", "remedies"],
        "expected_output": "Use cooling foods, aloe vera juice, coriander tea, and avoid spicy fried items."
    },
    {
        "question": "What should I eat to reduce Kapha?",
        "tags": ["kapha", "diet"],
        "expected_output": "Eat warm, light, and spiced foods. Avoid dairy and sweets to reduce Kapha heaviness."
    },
    {
        "question": "Give me home remedies for anxiety.",
        "tags": ["vata", "anxiety", "mind"],
        "expected_output": "Warm milk with nutmeg, slow breathing, self-oil massage, and grounding foods help reduce anxiety."
    },
    {
        "question": "Best herbs for boosting digestion?",
        "tags": ["agni", "digestion", "herbs"],
        "expected_output": "Ginger, cumin, coriander, and fennel improve digestive fire."
    },
    {
        "question": "How can I reduce hair fall with Ayurvedic remedies?",
        "tags": ["hair", "vata", "remedies"],
        "expected_output": "Warm oiling, consuming amla, and reducing stress help reduce hair fall."
    },
    {
        "question": "Natural treatment for constipation?",
        "tags": ["vata", "constipation", "digestion"],
        "expected_output": "Warm water, ghee at night, figs, and gentle oil massage help relieve constipation."
    },
    {
        "question": "How do I cool down Pitta quickly?",
        "tags": ["pitta", "heat", "cooling"],
        "expected_output": "Drink coconut water, use aloe vera, and practice cooling pranayama."
    },
    {
        "question": "What should I avoid eating if I have Kapha imbalance?",
        "tags": ["kapha", "avoid", "diet"],
        "expected_output": "Avoid sweets, dairy, cold drinks, and heavy fried foods."
    },
    {
        "question": "Best Ayurvedic routine for stress relief?",
        "tags": ["routine", "stress"],
        "expected_output": "Warm oil massage, grounding meals, early bedtime, and breathwork help reduce stress."
    },

    # -----------------------------
    # CATEGORY 3 — YOGA TRAINING (21–30)
    # -----------------------------

    {
        "question": "Which yoga poses reduce anxiety?",
        "tags": ["yoga", "anxiety"],
        "expected_output": "Child’s pose, forward folds, cat-cow, and deep belly breathing help reduce anxiety."
    },
    {
        "question": "Give me a short yoga routine for sleep.",
        "tags": ["sleep", "yoga", "relaxation"],
        "expected_output": "Legs-up-the-wall, butterfly pose, and slow exhalation breathing help calm the mind for sleep."
    },
    {
        "question": "What yoga should I do to reduce anger?",
        "tags": ["anger", "pitta", "yoga"],
        "expected_output": "Cooling yoga like moon salutations and sheetali pranayama help reduce anger."
    },
    {
        "question": "Give me yoga poses for digestion.",
        "tags": ["yoga", "digestion", "agni"],
        "expected_output": "Seated twist, wind-relieving pose, and cat-cow improve digestion."
    },
    {
        "question": "Best yoga poses for back pain?",
        "tags": ["yoga", "back_pain"],
        "expected_output": "Cat-cow, cobra pose, child’s pose, and bridge pose help ease back pain."
    },
    {
        "question": "What yoga is good for Vata imbalance?",
        "tags": ["vata", "yoga"],
        "expected_output": "Slow grounding yoga like child’s pose and forward folds help stabilize Vata."
    },
    {
        "question": "What yoga is good for Pitta imbalance?",
        "tags": ["pitta", "yoga"],
        "expected_output": "Cooling yoga, moon salutations, and supported forward bends help reduce Pitta."
    },
    {
        "question": "What yoga should Kapha people do daily?",
        "tags": ["kapha", "yoga"],
        "expected_output": "Dynamic flows, sun salutations, and energizing pranayama help reduce Kapha heaviness."
    },
    {
        "question": "Give me breathing techniques for stress.",
        "tags": ["pranayama", "stress", "breathing"],
        "expected_output": "Alternate nostril breathing, box breathing, and long exhalations help reduce stress."
    },
    {
        "question": "I want a 5-minute morning yoga routine. What can I do?",
        "tags": ["yoga", "morning", "routine"],
        "expected_output": "Cat-cow, standing stretch, forward fold, and seated twist make a quick 5-minute routine."
    },

    # -----------------------------
    # CATEGORY 4 — EMOTIONAL WELLNESS (31–40)
    # -----------------------------

    {
        "question": "I feel anxious every night before sleeping. What should I do?",
        "tags": ["anxiety", "sleep", "vata"],
        "expected_output": "Warm milk, journaling, slow breathing, and reducing screen time help lower nighttime anxiety."
    },
    {
        "question": "I get mood swings throughout the day. Any Ayurvedic explanation?",
        "tags": ["mood", "vata", "pitta"],
        "expected_output": "Mood swings appear when Vata fluctuates or Pitta rises. Consistent meals and hydration help."
    },
    {
        "question": "I feel overwhelmed easily. Can Ayurveda help me feel calmer?",
        "tags": ["stress", "mind", "vata"],
        "expected_output": "Warm grounding meals, oil massage, and calming breathwork help soothe the mind."
    },
    {
        "question": "I'm not sad but I feel emotionally numb. Why?",
        "tags": ["kapha", "emotions"],
        "expected_output": "Emotional numbness reflects Kapha heaviness. Movement, sunlight, and light foods help uplift mood."
    },
    {
        "question": "How can I stay emotionally balanced during stressful weeks?",
        "tags": ["stress", "mind"],
        "expected_output": "Grounding routines, warm meals, mindful breaks, and regular sleep help emotional balance."
    },
    {
        "question": "I feel angry very quickly these days. What can calm my mind?",
        "tags": ["pitta", "anger"],
        "expected_output": "Cooling practices like sheetali pranayama and avoiding heat help calm Pitta emotions."
    },
    {
        "question": "My mind is always running even when I sit still. What should I do?",
        "tags": ["vata", "mind"],
        "expected_output": "Slow breathing, warm grounding foods, and consistent routines help settle the mind."
    },
    {
        "question": "I feel disconnected from my body. Does Ayurveda address this?",
        "tags": ["mind_body", "vata"],
        "expected_output": "Self-oil massage, grounding yoga, and mindful eating help reconnect mind and body."
    },
    {
        "question": "I am constantly tired even after sleeping well. Why?",
        "tags": ["kapha", "fatigue"],
        "expected_output": "Kapha heaviness can cause fatigue. Stimulating morning routines and light foods will help."
    },
    {
        "question": "I feel like crying without reason. Is this a sign of imbalance?",
        "tags": ["emotions", "vata"],
        "expected_output": "Emotional sensitivity is linked to Vata imbalance. Grounding meals and calming breathwork help."
    },

    # -----------------------------
    # CATEGORY 5 — LIFESTYLE & FOOD (41–50)
    # -----------------------------

    {
        "question": "What’s the best morning routine according to Ayurveda?",
        "tags": ["routine", "ayurveda"],
        "expected_output": "Wake early, scrape tongue, drink warm water, do light yoga, and eat a warm breakfast."
    },
    {
        "question": "How can I detox naturally without fasting?",
        "tags": ["detox", "digestion"],
        "expected_output": "Use warm water, ginger tea, light foods, and avoid heavy fried items."
    },
    {
        "question": "Which foods help improve my metabolism?",
        "tags": ["metabolism", "food"],
        "expected_output": "Ginger, cumin, turmeric, soups, and warm spiced meals improve metabolism."
    },
    {
        "question": "I get bloated after eating. Any Ayurvedic explanation?",
        "tags": ["bloating", "vata"],
        "expected_output": "Bloating is a Vata sign. Warm cooked meals and avoiding cold/raw foods help."
    },
    {
        "question": "What is the best food to balance Pitta in summer?",
        "tags": ["pitta", "summer"],
        "expected_output": "Coconut water, cucumber, sweet fruits, and cooling herbs balance Pitta."
    },
    {
        "question": "I feel heavy after meals. What should I avoid eating?",
        "tags": ["kapha", "digestion"],
        "expected_output": "Avoid dairy, sweets, and fried foods. Have warm, lightly spiced meals."
    },
    {
        "question": "Is cold water okay with meals?",
        "tags": ["digestion", "agni"],
        "expected_output": "Cold water weakens digestion. Drink warm or room-temperature water instead."
    },
    {
        "question": "What is a good night routine according to Ayurveda?",
        "tags": ["routine", "sleep"],
        "expected_output": "Warm bath, light dinner, no screens, oil massage, and slow breathing help restful sleep."
    },
    {
        "question": "How to reduce sugar cravings naturally?",
        "tags": ["cravings", "kapha"],
        "expected_output": "Warm teas, protein snacks, healthy fats, and grounding meals help reduce cravings."
    },
    {
        "question": "How to improve poor appetite?",
        "tags": ["digestion", "vata"],
        "expected_output": "Eat warm spiced foods, ginger + salt before meals, and avoid raw foods."
    },

    # -----------------------------
    # CATEGORY 6 — WOMEN’S WELLNESS (51–60)
    # -----------------------------

    {
        "question": "I have severe hair fall recently. What should I do?",
        "tags": ["hair_fall", "vata"],
        "expected_output": "Warm oil massage, amla, bhringraj, and reducing stress help reduce hair fall."
    },
    {
        "question": "My skin gets oily in the T-zone but dry elsewhere. How do I balance this?",
        "tags": ["skin", "pitta", "vata"],
        "expected_output": "Combination skin benefits from cooling diet and gentle hydrating oils."
    },
    {
        "question": "I have painful periods. Any Ayurvedic remedy?",
        "tags": ["period_pain", "women"],
        "expected_output": "Warm compress, sesame oil massage, ginger tea, and avoiding cold foods help reduce pain."
    },
    {
        "question": "I feel bloated during my periods. What can help?",
        "tags": ["period_bloat", "vata"],
        "expected_output": "Warm meals, fennel tea, and avoiding raw foods reduce bloating."
    },
    {
        "question": "What should I eat during PMS?",
        "tags": ["PMS", "women"],
        "expected_output": "Warm nourishing meals, dates, leafy greens, and hydration balance hormones."
    },
    {
        "question": "I have PCOS. Which Ayurvedic practices help?",
        "tags": ["PCOS", "kapha"],
        "expected_output": "Kapha-reducing foods, cinnamon tea, daily movement, and stress reduction support PCOS."
    },
    {
        "question": "My sleep becomes disturbed before periods. Why?",
        "tags": ["PMS", "sleep"],
        "expected_output": "Pre-period sleep issues come from Vata imbalance. Warm foot oiling helps."
    },
    {
        "question": "I have dark circles even though I sleep well. What should I do?",
        "tags": ["skin", "vata"],
        "expected_output": "Hydration, warm oil massage, and grounding food help reduce dark circles."
    },
    {
        "question": "How do I reduce acne naturally?",
        "tags": ["acne", "pitta"],
        "expected_output": "Cooling diet, aloe vera, neem, and avoiding spicy foods help clear acne."
    },
    {
        "question": "My nails are brittle and break easily. Any Ayurvedic advice?",
        "tags": ["nails", "vata"],
        "expected_output": "Include ghee, nuts, warm meals, and oil massage to strengthen nails."
    },

    # -----------------------------
    # CATEGORY 7 — SLEEP & INSOMNIA (61–70)
    # -----------------------------

    {
        "question": "I wake up between 2–3 AM every night. Is there an Ayurvedic reason?",
        "tags": ["sleep", "vata"],
        "expected_output": "Waking at that time reflects Vata imbalance. Warm meals and grounding routine help."
    },
    {
        "question": "I can fall asleep but wake up exhausted. Why?",
        "tags": ["kapha", "sleep"],
        "expected_output": "Kapha heaviness causes unrefreshed sleep. Light dinners and morning activity help."
    },
    {
        "question": "I get stressful dreams every night. What does this mean?",
        "tags": ["vata", "dreams"],
        "expected_output": "Chaotic dreams show Vata imbalance. Slow breathing before sleep helps."
    },
    {
        "question": "What is the best drink before bed for good sleep?",
        "tags": ["sleep", "routine"],
        "expected_output": "Warm milk with nutmeg or chamomile tea calms the mind."
    },
    {
        "question": "I cannot fall asleep early. What can I do?",
        "tags": ["sleep", "vata"],
        "expected_output": "Reduce stimulation in the evening and maintain consistent sleep timing."
    },
    {
        "question": "My mind races at bedtime. How can I slow it down?",
        "tags": ["vata", "anxiety"],
        "expected_output": "Do long exhalations, foot oil massage, and avoid caffeine after evening."
    },
    {
        "question": "Why do I wake up angry or irritated?",
        "tags": ["pitta", "sleep"],
        "expected_output": "Pitta imbalance may cause irritability. Cooling routines help."
    },
    {
        "question": "I get nightmares often. Why?",
        "tags": ["vata", "pitta", "sleep"],
        "expected_output": "Vata causes fearful dreams, Pitta causes aggressive dreams. Grounding & cooling help."
    },
    {
        "question": "I sleep a lot but still feel lazy. Any explanation?",
        "tags": ["kapha", "sleep"],
        "expected_output": "Kapha heaviness causes sluggishness. Morning yoga and light meals help."
    },
    {
        "question": "What is the best time to wake up according to Ayurveda?",
        "tags": ["routine", "ayurveda"],
        "expected_output": "Waking before sunrise supports good energy and clarity."
    },

    # -----------------------------
    # CATEGORY 8 — STRESS & BURNOUT (71–80)
    # -----------------------------

    {
        "question": "I feel mentally exhausted even if I don’t work much. What should I do?",
        "tags": ["burnout", "vata"],
        "expected_output": "This shows Vata depletion. Take breaks, eat warm meals, and do grounding practices."
    },
    {
        "question": "How do I recover from burnout quickly?",
        "tags": ["stress"],
        "expected_output": "Prioritize rest, warm food, slow yoga, and reducing multitasking."
    },
    {
        "question": "Small tasks overwhelm me. Any reason?",
        "tags": ["vata", "stress"],
        "expected_output": "Vata imbalance causes overwhelm. Grounding rituals help regulate the mind."
    },
    {
        "question": "I feel pressure in my chest when stressed. What helps?",
        "tags": ["anxiety", "breathing"],
        "expected_output": "Practice long exhalations and avoid caffeine to ease chest pressure."
    },
    {
        "question": "I feel sensitive to noise and light. Why?",
        "tags": ["vata", "sensitivity"],
        "expected_output": "This is Vata sensitivity. Grounding practices and warm food help."
    },
    {
        "question": "I start crying easily under stress. Any imbalance?",
        "tags": ["vata", "emotions"],
        "expected_output": "Emotional sensitivity is a Vata sign. Slow, grounding activities help."
    },
    {
        "question": "My shoulders are always tense. How can I relax them?",
        "tags": ["stress", "muscles"],
        "expected_output": "Warm oil massage, stretching, and deep breathing relieve tension."
    },
    {
        "question": "I shut down when overwhelmed. What can I do?",
        "tags": ["kapha", "stress"],
        "expected_output": "Kapha shutdown requires stimulation—movement, warm food, and sunlight."
    },
    {
        "question": "I get angry when stressed. What calms me down?",
        "tags": ["pitta", "anger"],
        "expected_output": "Cooling breathing, avoiding heat, and drinking coconut water help calm Pitta."
    },
    {
        "question": "I feel mentally scattered. Any Ayurvedic tip?",
        "tags": ["vata", "mind"],
        "expected_output": "Follow a stable routine, eat warm grounding meals, and do slow breathing."
    },

    # -----------------------------
    # CATEGORY 9 — WEIGHT & METABOLISM (81–90)
    # -----------------------------

    {
        "question": "I gain weight easily. What can I do to reduce it?",
        "tags": ["kapha", "weight"],
        "expected_output": "Avoid heavy foods, use spices, and include daily movement."
    },
    {
        "question": "I want to lose weight naturally. Any Ayurvedic guideline?",
        "tags": ["kapha", "weight_loss"],
        "expected_output": "Warm light meals, ginger tea, and consistent exercise help reduce Kapha."
    },
    {
        "question": "My metabolism feels very slow. What improves it?",
        "tags": ["kapha", "metabolism"],
        "expected_output": "Use warming spices, light dinners, and dynamic yoga."
    },
    {
        "question": "I'm underweight and want to gain weight healthily.",
        "tags": ["vata", "weight_gain"],
        "expected_output": "Eat nourishing foods, healthy fats, and practice grounding routines."
    },
    {
        "question": "I feel hungry all the time. Why?",
        "tags": ["pitta", "hunger"],
        "expected_output": "Excessive hunger indicates high Pitta. Eat cooling foods frequently."
    },
    {
        "question": "I feel bloated and heavy after eating. What helps?",
        "tags": ["kapha", "digestion"],
        "expected_output": "Warm spiced meals and avoiding dairy help reduce Kapha bloating."
    },
    {
        "question": "I don’t feel hungry even after many hours. Why?",
        "tags": ["kapha", "digestion"],
        "expected_output": "Low appetite indicates Kapha imbalance. Ginger + salt before meals helps."
    },
    {
        "question": "How do I reduce belly fat naturally?",
        "tags": ["kapha", "weight_loss"],
        "expected_output": "Warm teas, dynamic yoga, and avoiding sugar help reduce abdominal fat."
    },
    {
        "question": "My body feels swollen sometimes. Any suggestion?",
        "tags": ["kapha", "water_retention"],
        "expected_output": "Avoid salt, drink warm water, and include coriander water for relief."
    },
    {
        "question": "I lose weight too fast. How do I stop it?",
        "tags": ["vata", "weight_loss"],
        "expected_output": "Eat grounding foods, healthy fats, and avoid fasting or cold foods."
    },

    # -----------------------------
    # CATEGORY 10 — SPECIAL CONDITIONS (91–100)
    # -----------------------------

    {
        "question": "I have thyroid issues. What lifestyle changes help?",
        "tags": ["thyroid", "metabolism"],
        "expected_output": "Warm spiced meals, stress reduction, and fixed routines help thyroid balance."
    },
    {
        "question": "Any natural support for diabetes according to Ayurveda?",
        "tags": ["diabetes", "kapha"],
        "expected_output": "Fenugreek, cinnamon, bitter gourd, and light meals help regulate sugar."
    },
    {
        "question": "I get frequent migraines. What can reduce them naturally?",
        "tags": ["migraine", "pitta"],
        "expected_output": "Cooling foods, avoiding heat, and sheetali breathing reduce migraine intensity."
    },
    {
        "question": "My joints crack and feel dry. What should I do?",
        "tags": ["vata", "joints"],
        "expected_output": "Oil massage, warm meals, and including ghee help lubricate joints."
    },
    {
        "question": "I get chest burning after eating. What can help?",
        "tags": ["pitta", "acidity"],
        "expected_output": "Aloe vera, coconut water, and reducing spicy foods help lower acidity."
    },
    {
        "question": "I feel dizzy sometimes. Is this related to a dosha?",
        "tags": ["vata", "symptoms"],
        "expected_output": "Dizziness often comes from Vata imbalance. Hydration and warm food help."
    },
    {
        "question": "I have sinus congestion. What natural remedies help?",
        "tags": ["kapha", "sinus"],
        "expected_output": "Steam inhalation, ginger tea, and avoiding dairy help reduce sinus congestion."
    },
    {
        "question": "My stomach makes noises after eating. Why?",
        "tags": ["vata", "digestion"],
        "expected_output": "Vata digestion causes sounds. Warm spiced meals help regulate digestion."
    },
    {
        "question": "What helps balance all three doshas?",
        "tags": ["tridosha", "routine"],
        "expected_output": "Warm meals, moderate exercise, mindful breathing, and early bedtime balance all doshas."
    },
    {
        "question": "How do I reduce inflammation naturally?",
        "tags": ["pitta", "inflammation"],
        "expected_output": "Cooling foods, turmeric, aloe vera, and avoiding spicy/oily meals help reduce inflammation."
    }
]
# ----------------------------------------------------


async def seed_llm_training_questions():
    """
    Seeds the llm_training_questions collection with all prompts.
    Skips duplicates using question text as unique key.
    """
    collection = db["llm_training_questions"]
    inserted_count = 0

    # Create text index for better search (runs only once)
    await collection.create_index("question", unique=True)
    await collection.create_index([("tags", "text")])

    for item in LLM_TRAINING_DATA:
        # Avoid inserting duplicates
        exists = await collection.find_one({"question": item["question"]})
        if exists:
            continue

        await collection.insert_one(item)
        inserted_count += 1

    print(f"✅ LLM Training Seed Complete — Inserted {inserted_count} new prompts.")


if __name__ == "__main__":
    asyncio.run(seed_llm_training_questions())
