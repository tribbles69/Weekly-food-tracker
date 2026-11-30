import json

# per 100g: kcal, protein, carbs (excl fibre), fat, fibre, sodium mg
F = {
 "bread":      (240, 9.0, 44, 2.0, 2.8, 420),
 "yoghurt":    (55, 10.0, 4.0, 0.2, 0, 50),
 "banana":     (90, 1.1, 21, 0.3, 1.4, 1),
 "milk":       (47, 3.6, 4.8, 1.7, 0, 44),
 "apple":      (52, 0.4, 12, 0.2, 2.0, 1),
 "grapes":     (68, 0.6, 16, 0.2, 0.9, 2),
 "bagel":      (260, 10.0, 49, 1.6, 2.5, 430),
 "jam":        (250, 0.4, 61, 0.1, 0.8, 15),
 "wrap":       (300, 8.5, 49, 7.0, 3.0, 560),
 "nandos":     (150, 27.0, 1.0, 4.5, 0, 450),
 "spinach":    (23, 2.9, 1.4, 0.4, 2.2, 80),
 "cucumber":   (12, 0.7, 1.8, 0.1, 0.6, 2),
 "beans":      (75, 4.7, 11, 0.3, 4.5, 200),
 "cheddar":    (416, 25.0, 0.1, 34.9, 0, 680),
 "tuna":       (110, 25.0, 0, 0.8, 0, 300),
 "pork_roast": (230, 28.0, 0, 13.0, 0, 70),
 "tin_pot":    (62, 1.5, 13, 0.1, 1.5, 60),
 "oil":        (900, 0, 0, 100, 0, 0),
 "parsnip":    (70, 1.2, 15, 0.3, 4.6, 10),
 "carrot":     (40, 0.8, 8, 0.3, 2.6, 60),
 "swede":      (35, 1.0, 7, 0.2, 2.3, 15),
 "red_cabbage":(30, 1.4, 5.5, 0.2, 2.1, 25),
 "gravy":      (25, 0.5, 5, 0.3, 0, 300),
 "rice_dry":   (355, 7.5, 78, 0.8, 1.0, 5),
 "peas":       (80, 5.4, 10, 0.9, 5.1, 5),
 "sweetcorn":  (86, 3.0, 17, 1.4, 2.0, 10),
 "chicken_roast": (170, 28.0, 0, 6.5, 0, 75),
 "sweet_potato": (86, 1.6, 18, 0.1, 3.0, 55),
 "squash":     (45, 1.0, 10, 0.1, 2.0, 4),
 "red_onion":  (40, 1.1, 8, 0.1, 1.7, 4),
 "green_beans":(30, 1.8, 4, 0.2, 3.4, 5),
 "little_gem": (15, 1.2, 2, 0.3, 1.2, 10),
 "rocket":     (25, 2.6, 2, 0.7, 1.6, 27),
 "chickpeas":  (120, 7.0, 15, 2.5, 5.0, 150),
 "olive_oil":  (900, 0, 0, 100, 0, 0),
 "pork_mince": (125, 21.0, 0, 5.0, 0, 70),
 "lentils_dry":(330, 24.0, 50, 1.3, 11, 10),
 "tomatoes":   (22, 1.1, 3.8, 0.1, 1.0, 10),
 "fusilli_ww": (340, 13.0, 63, 2.5, 9.0, 5),
 "chicken_breast": (110, 24.0, 0, 1.5, 0, 60),
 "savoy":      (27, 2.0, 4, 0.2, 3.0, 20),
 "beansprouts":(30, 3.0, 4, 0.2, 1.5, 6),
 "soy_rs":     (60, 7.0, 6, 0, 0, 3500),
 "kidney":     (100, 7.0, 14, 0.5, 6.0, 150),
 "black_beans":(110, 7.5, 15, 0.6, 7.0, 150),
 "butter_beans":(90, 6.0, 13, 0.5, 5.0, 150),
 "baking_potato": (77, 2.0, 17, 0.1, 1.8, 6),
 "mushrooms":  (13, 1.8, 0.4, 0.5, 1.0, 5),
 "pesto":      (450, 5.0, 4, 45, 1.0, 1200),
 "light_yog_sauce": (55, 10.0, 4, 0.2, 0, 50),
 "pb": (610, 26.0, 12, 50, 7.0, 120),
 "granola": (440, 9.0, 62, 15, 6.0, 50),
 "berries": (35, 0.9, 6, 0.2, 3.0, 2),
 "peppers": (30, 1.0, 5, 0.3, 1.7, 3),
 "broccoli": (35, 3.5, 3, 0.6, 3.0, 10),
 "mozzarella_light": (165, 19.0, 1, 9.0, 0, 400),
 "panko": (370, 12.0, 75, 2.0, 3.0, 300),
 "potato_mash": (77, 2.0, 17, 0.1, 1.8, 6),
 "rice_cakes": (390, 8.0, 81, 3.0, 3.0, 10),
 "beef_roast": (175, 30.0, 0, 6.0, 0, 55),
 "lamb_roast": (235, 26.0, 0, 14.5, 0, 70),
 "sprouts": (42, 3.4, 4, 0.3, 4.1, 10),
}

NAMES = {
 "bread":"Bread","yoghurt":"Fat-free Greek-style yoghurt","banana":"Banana","milk":"Semi-skimmed milk",
 "apple":"Apple","grapes":"Grapes","bagel":"Plain bagel","jam":"Jam","wrap":"Tortilla wrap",
 "nandos":"Nando's chicken (church)","spinach":"Spinach","cucumber":"Cucumber","beans":"Reduced-salt baked beans",
 "cheddar":"Mature cheddar","tuna":"Tuna in spring water","pork_roast":"Roast pork shoulder (no crackling)",
 "tin_pot":"Tinned new potatoes","oil":"Oil","parsnip":"Parsnip","carrot":"Carrot","swede":"Swede",
 "red_cabbage":"Red cabbage","gravy":"Gravy (meat juices)","rice_dry":"Rice (dry weight)","peas":"Peas",
 "sweetcorn":"Sweetcorn","chicken_roast":"Roast chicken, skin off","sweet_potato":"Sweet potato",
 "squash":"Butternut squash","red_onion":"Red onion","green_beans":"Green beans","little_gem":"Little gem",
 "rocket":"Rocket","chickpeas":"Chickpeas (drained)","olive_oil":"Olive oil","pork_mince":"5% pork mince (raw)",
 "lentils_dry":"Red lentils (dry)","tomatoes":"Chopped tomatoes","fusilli_ww":"Wholewheat fusilli (dry)",
 "chicken_breast":"Chicken breast (raw)","savoy":"Savoy cabbage","beansprouts":"Beansprouts",
 "soy_rs":"Reduced-salt soy sauce","kidney":"Kidney beans (drained)","black_beans":"Black beans (drained)",
 "butter_beans":"Butter beans (drained)","baking_potato":"Baking potato","mushrooms":"Mushrooms",
 "pesto":"Green pesto","light_yog_sauce":"Yoghurt (stirred in)","pb":"Pip & Nut peanut butter","granola":"Granola","berries":"Frozen mixed fruit","peppers":"Peppers","broccoli":"Tenderstem broccoli","mozzarella_light":"Light mozzarella","panko":"Panko breadcrumbs (egg-free)","potato_mash":"Potatoes, for mash","rice_cakes":"Unsalted rice cakes (about 5)","beef_roast":"Roast beef (cooked, lean)","lamb_roast":"Roast lamb shoulder (cooked, fat trimmed)","sprouts":"Brussels sprouts",
}

def macro(items):
    t = [0]*6
    for k, g in items.items():
        v = F[k]
        for i in range(6):
            t[i] += v[i]*g/100
    return {"kcal":round(t[0]),"p":round(t[1]),"c":round(t[2]),"f":round(t[3]),"fib":round(t[4]),"na":round(t[5])}

# Fixed slots (every day). A = Aaron, C = Chelsea
FIXED = {
 "snack10": {"time":"10:00","name":"Fruit","A":{"apple":150},"C":{"apple":150}},
 "snack2":  {"time":"14:00","name":"Pre-gym snack","A":{"rice_cakes":40,"jam":20,"yoghurt":150},"C":{"grapes":100,"yoghurt":150,"bread":40,"pb":15}},
 "wrap":    {"time":"15:50","name":"Post-gym wrap","A":{"wrap":62,"nandos":100,"spinach":20,"cucumber":30},"C":{}},
}
WEEKDAY_BFAST = {"name":"Yoghurt and granola with fruit",
  "A":{"yoghurt":150,"granola":40,"banana":120,"milk":568},
  "C":{"yoghurt":150,"granola":40,"berries":80,"milk":200},
  "steps":["Aaron: slice a banana on top. Chelsea: take the frozen fruit out the night before so it's thawed by morning, or microwave it for 30 seconds.","Spoon the yoghurt into a bowl, then add the fruit and the granola on top. Weigh the granola: it's easy to pour double.","Aaron: a pint of milk with it. Chelsea: a glass of milk (200ml) with it, for iodine and calcium."]}

DAYS = [
 {"day":"Sun","date":"29 Nov","iso":"2026-11-29","week":1,
  "breakfast":{"name":"Beans on toast with cheese",
     "A":{"bread":80,"beans":200,"cheddar":15,"milk":568},"C":{"bread":80,"beans":200,"cheddar":15},
     "steps":["Warm the beans gently in a pan.","Toast the bread, pile the beans on and grate the cheese over.","Aaron: a pint of milk with it."]},
  "lunch":{"name":"Small tuna and cucumber sandwich",
     "A":{"bread":80,"tuna":100,"cucumber":40,"yoghurt":20},"C":{"bread":80,"tuna":80,"cucumber":40,"yoghurt":20},
     "steps":["Mix the drained tuna with a spoon of yoghurt and black pepper (no mayo).","Fill the bread with tuna and sliced cucumber."]},
  "dinner":{"name":"Roast pork dinner",
     "A":{"pork_roast":240,"tin_pot":200,"oil":5,"parsnip":80,"carrot":80,"swede":80,"red_cabbage":80,"gravy":80},
     "C":{"pork_roast":150,"tin_pot":200,"oil":5,"parsnip":80,"carrot":80,"swede":80,"red_cabbage":80,"gravy":80},
     "batch":"Cooks the whole 1.5kg shoulder. Any leftover goes in Monday's lunch.",
     "steps":["Defrosted shoulder in at 220C for 30 min for the crackling, then 160C for about 2.5 hours until it pulls apart.","Drain and rinse 3 tins of new potatoes, pat dry, toss in 1 tbsp oil and roast for the last 45 min. Add the parsnips to the same tray.","Boil the carrot and swede together for 20 min and mash with black pepper.","Shred the red cabbage and simmer for 30 min with a splash of vinegar and a grated apple.","Skim the fat off the meat juices, add a low-salt stock cube and water, and thicken with a little cornflour.","Take the crackling off your plates. It's where most of the fat is."]}},
 {"day":"Mon","date":"30 Nov","iso":"2026-11-30","week":1,
  "lunch":{"name":"Pork (or Nando's chicken), rice, peas and sweetcorn",
     "A":{"nandos":130,"rice_dry":70,"peas":80,"sweetcorn":60},"C":{"nandos":120,"rice_dry":75,"peas":80,"sweetcorn":60},
     "steps":["Boil a bag of rice.","Microwave the peas and sweetcorn.","Use leftover roast pork if it survived (same weight), otherwise the Nando's chicken."]},
  "dinner":{"name":"Small chicken tray bake",
     "A":{"chicken_roast":180,"sweet_potato":150,"squash":120,"red_onion":60,"green_beans":100,"oil":5},
     "C":{"chicken_roast":140,"sweet_potato":200,"squash":150,"red_onion":60,"green_beans":100,"oil":5},
     "batch":"One whole small chicken. Anything left goes in Tuesday's salad.",
     "steps":["Oven to 200C. Sit the defrosted chicken in a big tray.","Chop the sweet potato, squash and red onion into chunks, toss with 1 tbsp oil, paprika and garlic, and spread them round the bird.","Roast for about 1 hr 20 min, until the juices run clear.","Microwave the green beans for the last few minutes.","Pull the meat off and leave the skin behind."]}},
 {"day":"Tue","date":"1 Dec","iso":"2026-12-01","week":1,
  "lunch":{"name":"Mediterranean salad with tuna and chickpeas",
     "A":{"tuna":130,"chickpeas":100,"rocket":30,"little_gem":60,"cucumber":60,"red_onion":20,"olive_oil":5,"bread":40},
     "C":{"tuna":100,"chickpeas":120,"rocket":30,"little_gem":60,"cucumber":60,"red_onion":20,"olive_oil":8,"bread":40},
     "steps":["Rinse and drain the chickpeas.","Toss the rocket, little gem, cucumber and finely sliced red onion together.","Add the tuna and chickpeas. Dress with the olive oil and a squeeze of lemon.","A slice of bread on the side."]},
  "dinner":{"name":"Pork and red lentil bolognese",
     "A":{"pork_mince":150,"lentils_dry":25,"tomatoes":150,"red_onion":40,"fusilli_ww":70,"oil":3},
     "C":{"pork_mince":110,"lentils_dry":30,"tomatoes":150,"red_onion":40,"fusilli_ww":85,"oil":3},
     "batch":"Double batch: 500g mince, 150g lentils, 3 tins of tomatoes. Tomorrow's lunch is the same portion again.",
     "steps":["Soften 2 chopped onions and garlic in 1 tbsp oil.","Brown the 500g mince and drain off any fat.","Add the 150g dry red lentils, 3 tins of chopped tomatoes, a tin of water, a low-salt stock cube and dried herbs.","Simmer for 25 min, stirring, until the lentils have melted in.","Cook the fusilli. Box up tomorrow's lunches before you serve."]}},
 {"day":"Wed","date":"2 Dec","iso":"2026-12-02","week":1,
  "lunch":{"name":"Leftover bolognese","same_as":"Tue dinner"},
  "dinner":{"name":"Chicken, chickpea and spinach curry",
     "A":{"chicken_breast":180,"chickpeas":60,"tomatoes":120,"red_onion":40,"spinach":60,"light_yog_sauce":30,"rice_dry":60,"oil":3},
     "C":{"chicken_breast":130,"chickpeas":70,"tomatoes":120,"red_onion":40,"spinach":60,"light_yog_sauce":30,"rice_dry":75,"oil":3},
     "batch":"Double batch: about 750g chicken breast, 2 tins chickpeas, 2 tins tomatoes. Cook an extra bag of rice for Thursday's stir fry.",
     "steps":["Fry 2 onions, garlic and 3 tbsp curry powder in 1 tbsp oil for 3 min.","Add the diced chicken and brown it.","Add the tomatoes and drained chickpeas and simmer for 20 min.","Stir in the spinach (frozen is fine) until it wilts. Take it off the heat and stir in the yoghurt.","Serve with rice. Box up tomorrow's lunches."]}},
 {"day":"Thu","date":"3 Dec","iso":"2026-12-03","week":1,
  "lunch":{"name":"Leftover curry","same_as":"Wed dinner"},
  "dinner":{"name":"Chicken stir fry on rice",
     "A":{"chicken_breast":170,"savoy":100,"green_beans":80,"beansprouts":80,"red_onion":40,"rice_dry":60,"oil":5,"soy_rs":5},
     "C":{"chicken_breast":130,"savoy":100,"green_beans":80,"beansprouts":80,"red_onion":40,"rice_dry":80,"oil":5,"soy_rs":5},
     "steps":["Slice the chicken thin and stir fry in 1 tbsp oil until it's cooked through. Take it out of the pan.","Stir fry the onion, green beans and shredded savoy for 4 min, then the beansprouts for 1 min.","Tip in Wednesday's spare cooked rice and fry until hot.","Put the chicken back in. Season with garlic, ginger and 1 tsp reduced-salt soy sauce each, and no more than that."]}},
 {"day":"Fri","date":"4 Dec","iso":"2026-12-04","week":1,
  "lunch":{"name":"Tuna and butter bean salad",
     "A":{"tuna":130,"butter_beans":100,"little_gem":60,"cucumber":60,"red_onion":20,"olive_oil":5,"baking_potato":200},
     "C":{"tuna":100,"butter_beans":120,"little_gem":60,"cucumber":60,"red_onion":20,"olive_oil":8,"baking_potato":150},
     "steps":["Microwave a jacket potato each for 8–10 min.","Mix the drained butter beans, tuna, red onion, cucumber and lettuce.","Dress with olive oil, lemon and pepper."]},
  "dinner":{"name":"Pork and bean chilli",
     "A":{"pork_mince":140,"kidney":60,"black_beans":60,"tomatoes":150,"red_onion":40,"sweetcorn":40,"rice_dry":60,"oil":3},
     "C":{"pork_mince":100,"kidney":70,"black_beans":70,"tomatoes":150,"red_onion":40,"sweetcorn":40,"rice_dry":75,"oil":3},
     "batch":"Double batch: 500g mince, a tin each of kidney and black beans, 3 tins of tomatoes. Saturday's lunch comes out of it.",
     "steps":["Soften 2 onions and garlic in 1 tbsp oil.","Brown the mince and drain off any fat.","Add 2 tsp each of chilli powder, cumin and smoked paprika and stir for 1 min.","Add the tomatoes, beans and sweetcorn and simmer for 25 min.","Serve on rice. Keep the rest for Saturday."]}},
 {"day":"Sat","date":"5 Dec","iso":"2026-12-05","week":1,
  "breakfast":{"name":"Egg-free fry-up",
     "A":{"beans":200,"mushrooms":100,"bread":80,"oil":3,"milk":568},"C":{"beans":200,"mushrooms":100,"bread":80,"oil":3},
     "steps":["Fry the sliced mushrooms in a little oil.","Warm the beans.","Toast the bread and plate it all up. Aaron: a pint of milk."]},
  "lunch":{"name":"Jacket potatoes with leftover chilli",
     "A":{"baking_potato":250,"pork_mince":110,"kidney":45,"black_beans":45,"tomatoes":110,"red_onion":30,"sweetcorn":30,"cheddar":15},
     "C":{"baking_potato":200,"pork_mince":80,"kidney":55,"black_beans":55,"tomatoes":110,"red_onion":30,"sweetcorn":30,"cheddar":15},
     "steps":["Microwave the jacket potatoes for 8–10 min, then crisp them in the oven if you've got time.","Reheat the chilli until it's piping hot.","Top with the chilli and a little grated cheese."]},
  "dinner":{"name":"Chicken pesto pasta with peas and spinach",
     "A":{"chicken_breast":200,"fusilli_ww":90,"pesto":15,"peas":80,"spinach":40},
     "C":{"chicken_breast":120,"fusilli_ww":90,"pesto":15,"peas":80,"spinach":40},
     "steps":["Cook the fusilli, adding the peas for the last 3 min.","Fry the sliced chicken in a dry non-stick pan until it's cooked through.","Drain the pasta, saving a splash of the water. Stir in the pesto (a level tablespoon each), the spinach and the chicken, and loosen it with the pasta water."]}},
]


WEEK2 = [
 {"day":"Sun","date":"6 Dec","iso":"2026-12-06","week":2,
  "breakfast":DAYS[0]["breakfast"],"lunch":DAYS[0]["lunch"],"dinner":DAYS[0]["dinner"]},
 {"day":"Mon","date":"7 Dec","iso":"2026-12-07","week":2,
  "lunch":DAYS[1]["lunch"],
  "dinner":{"name":"Chicken parmesan with Mediterranean veg and tenderstem broccoli",
     "A":{"chicken_breast":190,"panko":15,"mozzarella_light":30,"tomatoes":100,"oil":5,"peppers":100,"red_onion":50,"squash":120,"broccoli":100},
     "C":{"chicken_breast":140,"panko":15,"mozzarella_light":30,"tomatoes":100,"oil":5,"peppers":100,"red_onion":50,"squash":150,"broccoli":100,"tin_pot":150},
     "steps":["Oven to 200C. Chop the peppers, red onion and squash into chunks, toss with 1 tbsp oil and dried oregano, and roast for 35 min.","Butterfly each chicken breast or bash it thin. Dip in a little milk, then press into the panko (no egg needed).","Bake the chicken on a lined tray for 18 min.","Spoon over tomatoes simmered with garlic and basil, top with torn light mozzarella, and bake for 7 more min until it bubbles.","Steam or boil the tenderstem for 4 min.","Chelsea: roasted tinned potatoes on the side if she wants the carbs (they're in her numbers)."]}},
 {"day":"Tue","date":"8 Dec","iso":"2026-12-08","week":2,
  "lunch":DAYS[2]["lunch"],
  "dinner":{"name":"Pork and lentil meatballs in tomato sauce with fusilli",
     "A":{"pork_mince":150,"lentils_dry":20,"panko":10,"tomatoes":150,"red_onion":40,"fusilli_ww":70,"oil":3,"spinach":40},
     "C":{"pork_mince":110,"lentils_dry":25,"panko":10,"tomatoes":150,"red_onion":40,"fusilli_ww":85,"oil":3,"spinach":40},
     "batch":"Double batch: 500g mince, 100g red lentils cooked and cooled, 60g panko, 3 tins of tomatoes. Tomorrow's lunch is the same portion again.",
     "steps":["Boil the red lentils for 12 min, drain and let them cool.","Mix the mince, lentils, panko, grated garlic, dried herbs and a splash of milk. Roll into about 30 small meatballs.","Bake at 200C for 18 min, which is less greasy than frying.","Meanwhile, simmer the onion, garlic and tomatoes for 15 min. Add the meatballs and stir the spinach through.","Serve on fusilli. Box up tomorrow's lunches."]}},
 {"day":"Wed","date":"9 Dec","iso":"2026-12-09","week":2,
  "lunch":{"name":"Leftover meatballs","same_as":"Tue dinner"},
  "dinner":{"name":"Chicken burrito bowls",
     "A":{"chicken_breast":180,"black_beans":70,"sweetcorn":50,"peppers":80,"red_onion":40,"rice_dry":45,"little_gem":40,"yoghurt":40,"oil":4},
     "C":{"chicken_breast":130,"black_beans":80,"sweetcorn":50,"peppers":80,"red_onion":40,"rice_dry":60,"little_gem":40,"yoghurt":40,"oil":4},
     "batch":"Double batch: about 700g chicken, 2 tins of black beans. Tomorrow's lunch is the same bowl again.",
     "steps":["Slice the chicken, peppers and onion. Toss with 1 tbsp oil, smoked paprika, cumin and garlic (no salt).","Fry or tray bake at 220C for 20 min.","Warm the black beans and sweetcorn together.","Build the bowls: rice, beans and corn, chicken and peppers, shredded lettuce, and a spoon of yoghurt as soured cream."]}},
 {"day":"Thu","date":"10 Dec","iso":"2026-12-10","week":2,
  "lunch":{"name":"Leftover burrito bowl","same_as":"Wed dinner"},
  "dinner":{"name":"Chicken, mash, peas, carrots and gravy",
     "A":{"chicken_breast":180,"potato_mash":250,"milk":40,"peas":80,"carrot":80,"gravy":80,"oil":3},
     "C":{"chicken_breast":130,"potato_mash":300,"milk":40,"peas":80,"carrot":80,"gravy":80,"oil":3},
     "steps":["Peel and chunk the potatoes and boil for 20 min. Drain and mash with the warm milk and black pepper. No butter needed, but a small knob won't hurt.","Season the chicken breasts with garlic and herbs and pan fry in 1 tsp oil, 6–7 min a side, or bake at 200C for 22 min.","Boil the carrots and peas.","Make the gravy with a low-salt stock cube and cornflour, not full-salt granules."]}},
 {"day":"Fri","date":"11 Dec","iso":"2026-12-11","week":2,
  "lunch":DAYS[5]["lunch"],"dinner":DAYS[5]["dinner"]},
 {"day":"Sat","date":"12 Dec","iso":"2026-12-12","week":2,
  "breakfast":DAYS[6]["breakfast"],"lunch":DAYS[6]["lunch"],
  "dinner":{"name":"Chicken kebab wraps with garlic yoghurt",
     "A":{"chicken_breast":190,"wrap":62,"little_gem":40,"cucumber":50,"red_onion":20,"red_cabbage":40,"yoghurt":50,"tin_pot":150,"oil":5},
     "C":{"chicken_breast":130,"wrap":62,"little_gem":40,"cucumber":50,"red_onion":20,"red_cabbage":40,"yoghurt":50,"tin_pot":200,"oil":5},
     "steps":["Marinate the sliced chicken in a spoon of yoghurt with cumin, paprika, garlic and lemon for 30 min if you have time.","Cook it in a hot pan or under the grill for 8–10 min.","Roast the tinned potatoes, drained and rinsed, with the oil and paprika as wedges.","Mix the rest of the yoghurt with grated garlic and a squeeze of lemon.","Fill the warmed wraps with chicken, shredded lettuce, cucumber, onion and red cabbage, then the garlic yoghurt."]}},
]
DAYS = DAYS + WEEK2

# --- 28 Nov haul: beef roast Sun 29, beef leftovers Mon, lamb Thu (week 1 only) ---
DAYS[0]["dinner"] = {"name":"Roast beef dinner",
  "A":{"beef_roast":250,"tin_pot":280,"oil":8,"sprouts":80,"savoy":80,"broccoli":80,"gravy":80},
  "C":{"beef_roast":170,"tin_pot":280,"oil":8,"sprouts":80,"savoy":80,"broccoli":80,"gravy":80},
  "batch":"A 1.5kg raw joint gives roughly 1kg of cooked beef. Dinner for three uses about 550g. Keep about 450g back for Monday's lunch and the Mon and Tue wraps, and slice it thin while it's cold.",
  "steps":["Take the joint out of the fridge 30 min before. Rub it with pepper and a little oil, no salt.","Brown it at 220C for 20 min, then turn down to 180C. Give it 20 min per 500g for medium (about 1 hr for 1.5kg), or 25 min per 500g for well done.","Rest it under foil for 20 min before carving. That's when the roasties finish.","Drain and rinse 3 tins of new potatoes, pat dry, toss in 1 tbsp oil and roast at 200C for 45 min.","Halve the sprouts and roast them on the potato tray for the last 25 min.","Steam or boil the broccoli and shredded cabbage for 4–5 min.","Make the gravy from the tray juices (skim the fat), a low-salt stock cube and cornflour."]}
DAYS[1]["lunch"] = {"name":"Cold roast beef with rice, peas and sweetcorn",
  "A":{"beef_roast":140,"rice_dry":70,"peas":80,"sweetcorn":60},"C":{"beef_roast":110,"rice_dry":75,"peas":80,"sweetcorn":60},
  "steps":["Boil a bag of rice.","Microwave the peas and sweetcorn.","Slice the cold beef thin. It's good cold, or warmed briefly in a splash of leftover gravy."]}
DAYS[1]["wrap_meat"] = "beef_roast"
DAYS[2]["wrap_meat"] = "beef_roast"
DAYS[4]["dinner"] = {"name":"Slow-roast lamb shoulder with roast veg",
  "A":{"lamb_roast":150,"sweet_potato":120,"squash":100,"red_onion":40,"green_beans":80,"oil":3},
  "C":{"lamb_roast":110,"sweet_potato":150,"squash":120,"red_onion":40,"green_beans":80,"tin_pot":100,"oil":3},
  "batch":"One 600g shoulder gives about 350g of meat for the three of you. Chelsea puts it in at 4pm, so it's ready at 7pm.",
  "steps":["4pm: rub the lamb with garlic, rosemary and pepper. Sit it in a tin with a splash of water, cover tightly with foil, and cook at 160C.","6:15pm: take the foil off and turn the oven up to 200C. Put the chunked sweet potato, squash and red onion (tossed in 1 tsp oil) in a tray beside it.","7pm: rest the lamb for 10 min. Pull it apart and leave the fatty bits behind; shoulder is fattier than the pork or beef.","Microwave the green beans. Chelsea: warm some tinned potatoes in with the veg if she wants them."]}

# --- 30 Nov: leftover shredded chicken in Tue lunch; lamb moved to Tue; bolognese Wed, curry Thu ---
_tuna_salad = dict(DAYS[2]["lunch"]); _bolog = DAYS[2]["dinner"]; _curry = dict(DAYS[3]["dinner"]); _lamb = DAYS[4]["dinner"]
DAYS[2]["lunch"] = {"name":"Mediterranean salad with leftover chicken and chickpeas",
  "A":{"chicken_roast":120,"chickpeas":100,"rocket":30,"little_gem":60,"cucumber":60,"red_onion":20,"olive_oil":5,"bread":40},
  "C":{"chicken_roast":80,"chickpeas":120,"rocket":30,"little_gem":60,"cucumber":60,"red_onion":20,"olive_oil":8,"bread":40},
  "steps":["Rinse and drain the chickpeas.","Toss the rocket, little gem, cucumber and finely sliced red onion together.","Add the 200g leftover shredded chicken (about 120g Aaron, 80g Chelsea) and the chickpeas. Dress with the olive oil and a squeeze of lemon.","A slice of bread on the side."]}
DAYS[2]["dinner"] = _lamb
DAYS[3]["lunch"] = _tuna_salad
DAYS[3]["dinner"] = _bolog
DAYS[4]["lunch"] = {"name":"Leftover bolognese","same_as":"Wed dinner"}
_curry["batch"] = "Double batch: about 750g chicken breast, 2 tins chickpeas, 2 tins tomatoes. Tomorrow's lunch is the same portion again."
DAYS[4]["dinner"] = _curry
DAYS[5]["lunch"] = {"name":"Leftover curry","same_as":"Thu dinner"}

def resolve(meal, days, week=1):
    if "same_as" in meal:
        d, slot = meal["same_as"].split()
        src = next(x for x in days if x["day"] == d and x["week"] == week)[slot]
        m = dict(src); m["name"] = meal["name"]; m["steps"] = ["Reheat until piping hot. Portions are the same as last night's."]
        m.pop("batch", None)
        return m
    return meal

out = []
targets = {"A":{"kcal":2500,"p":185,"c":270,"f":75,"fib":30,"na":2400},"C":{"kcal":1900,"p":130,"c":210,"f":60,"fib":30,"na":2400}}
for d in DAYS:
    meals = []
    b = d.get("breakfast", WEEKDAY_BFAST)
    meals.append(("07:00","Breakfast",b))
    meals.append(("10:00","Snack",{"name":FIXED["snack10"]["name"],"A":FIXED["snack10"]["A"],"C":FIXED["snack10"]["C"],"steps":["Grab and go."]}))
    meals.append(("12:00","Lunch",resolve(d["lunch"],DAYS,d["week"])))
    meals.append(("14:00","Snack",{"name":"Rice cakes and yoghurt (Aaron) / grapes and yoghurt (Chelsea)","A":FIXED["snack2"]["A"],"C":FIXED["snack2"]["C"],"steps":["Aaron: unsalted rice cakes with jam, yoghurt on the side. They carry almost no salt, where a bagel has about 370mg. A bagel or 2 slices of toast with jam still work as an occasional swap.","Chelsea: grapes, a pot of yoghurt and a slice of toast with a thin layer of peanut butter."]}))
    if d["day"] not in ("Sat","Sun"):
        wm = d.get("wrap_meat")
        wa = dict(FIXED["wrap"]["A"])
        if wm:
            wa.pop("nandos"); wa = {"wrap":62, wm:100, "spinach":20, "cucumber":30}
        meals.append(("15:50","Post-gym",{"name":("Beef wrap (Aaron)" if wm=="beef_roast" else "Chicken wrap (Aaron)"),"A":wa,"C":{},"steps":[("Wrap with the cold roast beef, spinach and cucumber. It's lower in salt than the Nando's." if wm=="beef_roast" else "Wrap with the Nando's chicken, spinach and cucumber.")+" Eat before work at 4pm."]}))
    meals.append(("19:00","Dinner",resolve(d["dinner"],DAYS,d["week"])))
    dm = []
    tot = {"A":{k:0 for k in targets["A"]},"C":{k:0 for k in targets["A"]}}
    for time, slot, m in meals:
        entry = {"time":time,"slot":slot,"name":m["name"],"steps":m.get("steps",[]),"batch":m.get("batch")}
        for who in "AC":
            items = m.get(who,{})
            entry[who] = {"items":[{"name":NAMES[k],"g":g,"unit":"ml" if k in("milk",) else "g"} for k,g in items.items()],"macros":macro(items)}
            for k in tot[who]: tot[who][k] += entry[who]["macros"][k]
        dm.append(entry)
    out.append({"day":d["day"],"date":d["date"],"iso":d["iso"],"week":d["week"],"meals":dm,"totals":tot})

for d in out:
    a, c = d["totals"]["A"], d["totals"]["C"]
    print(d["day"], "A", a, "| C", c)

json.dump({"targets":targets,"days":out}, open("data.json","w"), indent=1)
